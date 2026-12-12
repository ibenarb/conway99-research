'use strict'
// All field arithmetic is modulo seven. Permutations map row indices to column indices.
function partitions(n, top=n){
    if(!n)return [[]]
    const rows=[]
    for(let i=1;i<=Math.min(top,n);i++)for(const p of partitions(n-i,i))rows.push([i,...p])
    return rows
}
function census(){
    function fixed(p){
        const counts={}
        for(const l of p)counts[l]=(counts[l]||0)+1
        function f(l,n){
            if(n<2)return n===0||l%2===0?1:0
            return (l%2===0?f(l,n-1):0)+(n-1)*l*f(l,n-2)
        }
        let result=1
        for(const [l,n] of Object.entries(counts))result*=f(+l,n)
        return result
    }
    function denom(p){
        const counts={}
        let product=1
        for(const l of p){
            counts[l]=(counts[l]||0)+1
            product*=2*l*counts[l]
        }
        return product
    }
    let ordered=0,swap=0,order=0
    for(let n=0;n<=6;n++)for(const pos of partitions(n))for(const neg of partitions(6-n)){
        const p=pos.concat(pos,neg.map(x=>2*x))
        const size=46080/(denom(pos)*denom(neg))
        ordered+=size*fixed(p)**2
        swap+=size*fixed(p.flatMap(i=>i%2?[i]:[i/2,i/2]))
        order+=size
    }
    return {order,ordered:ordered/order,fixed:swap/order,unordered:(ordered+swap)/(2*order)}
}
function matchingData(){
    const labels=Array.from({length:12},(_,i)=>i)
    function key(p){
        let s=0
        for(let i=0;i<12;i++)s=16*s+p[i]
        return s
    }
    const hex=p=>key(p).toString(16).padStart(12,'0')
    const match=[],idx=new Map()
    function add(p){
        const i=p.indexOf(-1)
        if(i===-1){
            idx.set(key(p),match.length)
            match.push(p.slice())
            return
        }
        for(let j=i+1;j<12;j++)if(p[j]===-1){
            p[i]=j
            p[j]=i
            add(p)
            p[i]=p[j]=-1
        }
    }
    add(labels.map(()=>-1))
    const t=Array(12)
    function image(p,g){
        for(let i=0;i<12;i++)t[g[i]]=g[p[i]]
        return idx.get(key(t))
    }
    return {labels,hex,match,image}
}
function enumeratePairs(data){
    const {match,hex,image}=data
    const group=[]
    function signed(p) {
        if(p.length===12){group.push(p);return}
        for(let i=0;i<12;i++)if(!p.includes(i))signed([...p,i,i^1])
    }
    signed([])
    const reps=[],toRep=[],classes=[],stabs=[]
    for(let i=0;i<match.length;i++) if(toRep[i]===undefined){
        const c=reps.length
        reps.push(i)
        const stabilizer=[]
        for(const g of group){
            const j=image(match[i],g)
            if(j===i)stabilizer.push(g)
            classes[j]=c
            if(toRep[j]===undefined){
                const inverse=Array(12)
                for(let k=0;k<12;k++)inverse[g[k]]=k
                toRep[j]=inverse
            }
        }
        stabs.push(stabilizer)
    }
    const rows=[],where=[]
    for(let c=0;c<reps.length;c++){
        const w=Array(match.length)
        for(let i=0;i<match.length;i++)if(w[i]===undefined){
            let h=0
            for(const g of stabs[c]){
                const j=image(match[i],g)
                if(i===j)h++
                w[j]=rows.length
            }
            rows.push({id:rows.length,p:reps[c],q:i,stabilizer:h,weight:group.length/h})
        }
        where.push(w)
    }
    for(const row of rows)row.swap=where[classes[row.q]][image(match[row.p],toRep[row.q])]
    if(!rows.every(r=>rows[r.swap].swap===r.id && rows[r.swap].weight===r.weight))throw Error('swap')
    return rows.filter(r=>r.id<=r.swap).map(r=>[r.id,r.swap,hex(match[r.p]),hex(match[r.q]),r.stabilizer,r.weight,r.weight*(r.id===r.swap?1:2)])
}
function eliminate(H){
    const n=H.length
    const W=H.map((row,i)=>row.concat(Array.from({length:n},(_,j)=>Number(j===i))))
    const piv=[]
    for(let j=0;j<n;j++){
        const r=piv.length
        const a=W.findIndex((v,i)=>i>=r && v[j])
        if(a<0)continue
        const t=W[a]
        W[a]=W[r]
        W[r]=t
        const inv=[0,1,4,5,2,3,6][t[j]]
        for(let k=0;k<2*n;k++)t[k]=t[k]*inv%7
        for(let i=0;i<n;i++)if(i!==r && W[i][j]){
            const f=7-W[i][j]
            for(let k=0;k<2*n;k++)W[i][k]=(W[i][k]+f*t[k])%7
        }
        piv.push(j)
    }
    return {piv,W}
}
function local(F,U){
    const H=Array.from({length:24},()=>Array(24).fill(0))
    for(let i=0;i<12;i++)for(let j=0;j<12;j++){
        H[i][j]=H[i+12][j+12]=1+2*(F[i]===j)
        H[i][j+12]=H[j+12][i]=((U[i]===j)+(F[i]===j)+3*(i===j)+6)%7
    }
    return eliminate(H)
}
function direct(F,U){
    const adj=Array.from({length:39},()=>Array(39).fill(0))
    function edge(i,j){adj[i][j]=adj[j][i]=1}
    for(let i=1;i<=14;i++)edge(0,i)
    edge(1,2)
    for(let i=0;i<12;i++){
        edge(3+i,3+F[i])
        edge(1,15+i)
        edge(2,27+i)
        edge(3+i,15+i)
        edge(3+i,27+i)
        edge(15+i,15+F[i])
        edge(27+i,27+F[i])
        edge(15+i,27+U[i])
    }
    return eliminate(adj.map((row,i)=>row.map((v,j)=>i===j?0:v?1:6))).piv.length
}
function pilot(data){
    const {labels,hex,match,image}=data
    const rows=[],tested={}
    for(const parts of partitions(12)){
        const generators=[],U=labels.slice()
        let start=0,centralizer=1,lastLength=0,repeat=0
        for(const length of parts){
            const rotation=labels.slice()
            for(let i=0;i<length;i++)rotation[start+i]=U[start+i]=start+(i+1)%length
            if(length>1)generators.push(rotation)
            if(lastLength===length){
                const swap=labels.slice()
                for(let i=0;i<length;i++){
                    swap[start+i]=start+i-length
                    swap[start+i-length]=start+i
                }
                generators.push(swap)
                repeat++
            }else repeat=1
            lastLength=length
            centralizer*=length*repeat
            start+=length
        }
        const seen=new Uint8Array(match.length)
        for(let i=0;i<match.length;i++)if(!seen[i]){
            const queue=[i]
            seen[i]=1
            for(let b=0;b<queue.length;b++){
                const m=match[queue[b]]
                for(const g of generators){
                    const j=image(m,g)
                    if(!seen[j]){
                        queue.push(j)
                        seen[j]=1
                    }
                }
            }
            const F=match[i], weight=46080*queue.length/centralizer
            if(!Number.isInteger(weight))throw Error('weight')
            const conflict=labels.some(j=>U[j]===F[j]&&U[F[j]]===j)
            const h=conflict?'overlap':local(F,U).piv.length
            if(!conflict && (tested[h]||0)<12){
                if(direct(F,U)!==14+h)throw Error('rank')
                tested[h]=(tested[h]||0)+1
            }
            rows.push([hex(F),hex(U),h,weight])
        }
    }
    return rows
}
function border(F,U){
    const labels=Array.from({length:12},(_,i)=>i)
    const Uinv=labels.map(i=>U.indexOf(i))
    const {W,piv}=local(F,U)
    const r=piv.length
    const pairs=[]
    for(let i=0;i<12;i++)for(let j=i+1;j<12;j++)if(j!==F[i])pairs.push([i,j])
    const masks=pairs.map(([i,j])=>labels.map(k=>Number(k===i || k===j)))
    const C=labels.map(i=>labels.map(j=>2-(U[i]===j)-(i===j)-(U[F[i]]===j)-(U[i]===F[j])))
    if(C.some(row=>row.some(v=>v<0)))return 'capacity'
    // Group contact choices by their projection to the cokernel.
    const left=pairs.map(([i,j])=>W.map(row=>row[24+i]+row[24+j]))
    const right=pairs.map(([i,j])=>W.map(row=>row[36+i]+row[36+j]))
    const buckets=new Map()
    for(let a=0;a<60;a++)for(let b=0;b<60;b++){
        const [i,j]=pairs[a], [k,l]=pairs[b]
        if(!C[i][k]||!C[i][l]||!C[j][k]||!C[j][l])continue
        let key=0
        for(let h=r;h<24;h++)key=7*key+(left[a][h]+right[b][h])%7
        if(!buckets.has(key))buckets.set(key,[])
        buckets.get(key).push(60*a+b)
    }
    const domains=[]
    const usedA=new Set(),usedB=new Set(),usedC=new Set()
    for(const v of masks){
        const base=labels.map(i=>(5+v[F[i]]+3*v[i])%7)
        const d=base.concat(base)
        const w=W.map(row=>row.slice(24).reduce((s,c,k)=>s+c*d[k],0)%7)
        const domain=[]
        domains.push(domain)
        let key=0
        for(let k=r;k<24;k++)key=7*key+6*w[k]%7
        next:for(const ab of buckets.get(key)||[]){
            const b=ab%60,a=(ab-b)/60,A=masks[a],B=masks[b]
            for(let i=0;i<12;i++){
                if(v[i]+A[F[i]]+B[U[i]]+A[i]>2 || v[i]+B[F[i]]+A[Uinv[i]]+B[i]>2)continue next
                if(v[i]+A[i]+B[i]>2)continue next
            }
            const z=piv.map((p,i)=>(w[i]+left[a][i]+right[b][i])%7)
            const col=piv.map(p=>(d[p]+(p<12?A[p]:B[p-12]))%7)
            if(r===20 && z.reduce((s,t,i)=>s+t*col[i],0)%7!==1)continue
            domain.push({a,b,z,col})
            usedA.add(a)
            usedB.add(b)
            for(const i of pairs[a])for(const j of pairs[b])usedC.add(i*12+j)
        }
        if(!domain.length)return 'empty'
    }
    if(usedA.size<60||usedB.size<60)return 'pair'
    for(let i=0;i<12;i++)for(let j=0;j<12;j++)if(C[i][j]&&!usedC.has(i*12+j))return 'cross'
    if(r===19)return 'open'
    // A single directed pass, in stable initial domain-size order.
    const order=pairs.map((_,i)=>i).sort((a,b)=>domains[a].length-domains[b].length)
    for(let l=0;l<60;l++)for(let m=0;m<60;m++)if(l!==m){
        const u=order[l],v=order[m]
        let offset=3
        for(const i of pairs[u])offset+=2*masks[v][F[i]]-masks[v][i]
        offset=((offset+7)*4)%7
        const filtered=[]
        for(const x of domains[u]){
            for(const y of domains[v]){
                if(x.a===y.a||x.b===y.b)continue
                let dot=0
                for(let k=0;k<20;k++)dot+=x.z[k]*y.col[k]
                const t=(dot+7-offset)%7
                if(t>1)continue
                let common=0
                for(const i of pairs[u])common+=masks[v][i]
                for(const i of pairs[x.a])common+=masks[y.a][i]
                for(const i of pairs[x.b])common+=masks[y.b][i]
                if(common+t>2)continue
                filtered.push(x)
                break
            }
        }
        if(!filtered.length)return 'arc'
        domains[u]=filtered
    }
    return 'open'
}
function assess(row){
    const [f,u,h]=row
    const decode=s=>[...s].map(c=>parseInt(c,16))
    if(h==='overlap')return 'overlap'
    if(h>20)return 'rank'
    if(h<19)return 'open'
    return border(decode(f),decode(u))
}
function summarise(count,pair,rows){
    const mass=(rows,k)=>rows.reduce((s,r)=>s+r[k],0)
    if(count.ordered!==3580||count.fixed!==362||count.unordered!==pair.length||mass(pair,6)!==108056025)throw Error('pairs')
    if(rows.length!==12634||mass(rows,3)!==479001600)throw Error('pilot')
    const tasks={Ada:[],Claude:[],Chatty:[]},counts={}
    for(const row of rows){
        const [f,u,h,w,status]=row
        const key=h+'_'+status
        if(!counts[key])counts[key]=[0,0]
        counts[key][0]++
        counts[key][1]+=w
        if(status==='open')tasks[h===20?'Ada':h===19?'Claude':'Chatty'].push([f,u,h,w])
    }
    for(const [role,list] of Object.entries(tasks)){
        const [number,total]=({Ada:[107,671160],Claude:[45,195200],Chatty:[76,424189]})[role]
        if(list.length!==number||mass(list,3)!==total)throw Error(role)
    }
    const csv=(header,rows)=>[header,...rows.map(row=>row.join(','))].join('\n')+'\n'
    const files={
        'PAARE.csv':csv('id,swap,P,Q,stab,gewicht,masse',pair),
        'PILOT.csv':csv('F,U,h,gewicht,status',rows),
        'BILANZ.json':JSON.stringify({count,counts},null,2)+'\n'
    }
    for(const [name,list] of Object.entries(tasks))files[name+'.csv']=csv('F,U,h,gewicht',list)
    return files
}
function run(){
    const data=matchingData()
    const rows=pilot(data).map(row=>[...row,assess(row)])
    return summarise(census(),enumeratePairs(data),rows)
}

if(require.main===module){
    const fs=require('node:fs')
    const path=require('node:path')
    const files=run()
    for(const [name,data] of Object.entries(files)){
        const file=path.join(__dirname,name)
        if(fs.existsSync(file)){
            const original=fs.readFileSync(file,'utf8').replaceAll('\r\n','\n')
            if(original!==data)throw Error('Abweichung: '+name)
        }else fs.writeFileSync(file,data,{flag:'wx'})
    }
    console.log(files['BILANZ.json'])
    console.log('Alle Tabellen erzeugt oder verglichen.')
}
