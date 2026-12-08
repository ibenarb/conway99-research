// Heuristische Suche nach positiven 71er-Bijektionen; Erfolg wird separat geprüft.
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <numeric>
#include <random>
#include <stdexcept>
#include <string>
#include <vector>

using Address = std::array<int, 2>;
using Mapping = std::array<int, 71>;

struct Delta {
    int remove[8], add[8], size = 0;
};

struct Search {
    Address left[71], right[71];
    int target[144], counts[144]{};
    Mapping match{};
    std::mt19937 rng;
    int score = 0;

    explicit Search(const char* path, unsigned seed) : rng(seed) {
        std::ifstream input(path);
        for (int &v : target) input >> v;
        for (auto addresses : {left, right})
            for (int i = 0; i < 71; ++i) input >> addresses[i][0] >> addresses[i][1];
        if (!input) throw std::runtime_error("invalid input");
        std::iota(match.begin(), match.end(), 0);
    }

    void reset() {
        std::shuffle(match.begin(), match.begin()+51, rng);
        std::shuffle(match.begin()+51, match.begin()+61, rng);
        std::shuffle(match.begin()+61, match.end(), rng);
        std::fill_n(counts, 144, 0);
        for (int i = 0; i < 71; ++i)
            for (int a : left[i]) for (int b : right[match[i]])
                if (a >= 0 && b >= 0) ++counts[12*a+b];
        score = 0;
        for (int i = 0; i < 144; ++i) score += std::max(0, counts[i]-target[i]);
    }

    Delta delta(int i, int j) const {
        Delta d;
        int nadd = 0;
        const Address &l = left[i], &m = left[j], &r = right[match[i]], &s = right[match[j]];
        for (int a : l) if (a >= 0 && a != m[0] && a != m[1]) {
            for (int b : r) if (b >= 0 && b != s[0] && b != s[1]) d.remove[d.size++] = 12*a+b;
            for (int b : s) if (b >= 0 && b != r[0] && b != r[1]) d.add[nadd++] = 12*a+b;
        }
        for (int a : m) if (a >= 0 && a != l[0] && a != l[1]) {
            for (int b : s) if (b >= 0 && b != r[0] && b != r[1]) d.remove[d.size++] = 12*a+b;
            for (int b : r) if (b >= 0 && b != s[0] && b != s[1]) d.add[nadd++] = 12*a+b;
        }
        return d;
    }

    int cost(const Delta &d) const {
        int difference = 0;
        for (int k = 0; k < d.size; ++k)
            difference += (counts[d.add[k]] >= target[d.add[k]]) - (counts[d.remove[k]] > target[d.remove[k]]);
        return difference;
    }

    void swap(int i, int j, const Delta &d, int change) {
        for (int k = 0; k < d.size; ++k) {
            --counts[d.remove[k]];
            ++counts[d.add[k]];
        }
        std::swap(match[i],match[j]);
        score += change;
    }

    bool solve(int rounds, std::ostream &log) {
        int best = 1000;
        Mapping record{};
        for (int r = 0; r < rounds; ++r) {
            reset();
            if (r % 9 != 0 && best < 1000) {
                Mapping keep = record;
                for (int i = 0; i < 71; ++i) {
                    auto found = std::find(match.begin(), match.end(), keep[i]);
                    int j = static_cast<int>(found - match.begin());
                    Delta d = delta(i,j);
                    swap(i,j,d,cost(d));
                }
            }
            const int stages = 24, steps = 8000;
            for (int stage = 0; stage < stages; ++stage) {
                double temp = (r == 0 ? 0.63 : 0.46) * std::pow(0.25, static_cast<double>(stage)/(stages-1));
                double accept[9];
                for (int n = 0; n <= 8; ++n) accept[n] = std::exp(-n/temp)*4294967296.0;
                for (int trial = 0; trial < steps; ++trial) {
                    int i = rng()%71;
                    int start = i < 51 ? 0 : (i < 61 ? 51 : 61);
                    int size = i < 51 ? 51 : 10;
                    int j = start + rng()%size;
                    if (i == j) continue;
                    Delta d = delta(i,j);
                    int diff = cost(d);
                    if (diff <= 0 || rng() < accept[diff]) {
                        swap(i,j,d,diff);
                        if (score < best) {
                            best = score;
                            record = match;
                            if (best <= 5) log << "best " << best << " round " << r << std::endl;
                            if (best == 0) return true;
                        }
                    }
                }
            }
        }
        log << "open " << best << std::endl;
        return false;
    }
};

int main(int argc, char **argv) {
    if (argc != 5) return 2;
    Search search(argv[1], static_cast<unsigned>(std::stoul(argv[3])));
    if (!search.solve(std::stoi(argv[4]), std::cerr)) return 3;
    std::ofstream out(argv[2]);
    for (int i = 0; i < 71; ++i) out << search.match[i] << '\n';
    return out.good() ? 0 : 4;
}
