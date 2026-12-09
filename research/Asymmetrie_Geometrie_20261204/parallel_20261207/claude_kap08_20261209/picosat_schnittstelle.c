#include "picosat.h"
#include <stddef.h>

#ifdef _WIN32
#define PUBLIC __declspec(dllexport)
#else
#define PUBLIC
#endif

PUBLIC void *init_context(int n) {
    PicoSAT *s = picosat_init();
    picosat_adjust(s, n);
    return s;
}

PUBLIC void add_block(PicoSAT *s, const int *values, size_t count) {
    for (size_t i = 0; i < count; ++i) picosat_add(s, values[i]);
}

PUBLIC int test_set(PicoSAT *s, const int *active, int count, int limit) {
    for (int i = 0; i < count; ++i) picosat_assume(s, active[i]);
    return picosat_sat(s, limit);
}

PUBLIC int failed(PicoSAT *s, int selector) {
    return picosat_failed_assumption(s, selector);
}

PUBLIC void close_context(PicoSAT *s) {
    picosat_reset(s);
}
