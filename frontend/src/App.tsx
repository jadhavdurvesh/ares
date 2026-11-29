import {useEffect,useMemo,useState} from 'react'
import {Activity,Crosshair,Globe2,Radio,Satellite,Shield,Target,Zap} from 'lucide-react'
import {Area,AreaChart,CartesianGrid,ResponsiveContainer,Tooltip,XAxis,YAxis} from 'recharts'
import type {World} from './types'

const empty:World={run_id:'',seed:42,turn:0,status:'standby',regions:[],factions:[],events:[],metrics:{stability:[],prosperity:[],research:[]}}

export default function App(){
 const [world,setWorld]=useState<World>(empty),[seed,setSeed]=useState(42),[selected,setSelected]=useState(''),[busy,setBusy]=useState(false),[link,setLink]=useState('CONNECTING'),[error,setError]=useState('')
 async function api(path:string,init?:RequestInit){const r=await fetch(path,{...init,headers:{'Content-Type':'application/json',...(init?.headers||{})}});if(!r.ok)throw new Error('API '+r.status);return r.json()}
 useEffect(()=>{api('/api/health').then(()=>setLink('LINK SECURE')).catch(()=>setLink('LINK OFFLINE'))},[])
 async function initialize(){setBusy(true);setError('');try{const w=await api('/api/runs',{method:'POST',body:JSON.stringify({seed,region_count:18})});setWorld(w);setSelected(w.regions[0]?.id||'')}catch(e){setError(e instanceof Error?e.message:'Initialization failed')}finally{setBusy(false)}}
 async function advance(){if(!world.run_id||busy)return;setBusy(true);setError('');try{setWorld(await api('/api/runs/'+world.run_id+'/advance',{method:'POST'}))}catch(e){setError(e instanceof Error?e.message:'Advance failed')}finally{setBusy(false)}}
 const region=world.regions.find(r=>r.id===selected),factions=world.factions,chart=useMemo(()=>world.metrics.stability.map((v,i)=>({turn:'T'+i,stability:v,prosperity:world.metrics.prosperity[i]||0})),[world.metrics])
 const avg=world.regions.length?world.regions.reduce((a,r)=>a+r.stability,0)/world.regions.length:0
 return <main className="ops">
  <header className="top"><div className="brand"><span className="crest">A</span><div><b>ARES <i>COMMAND</i></b><small>AUTONOMOUS STRATEGIC SIMULATION</small></div></div><nav><b>OVERVIEW</b><span>THEATRES</span><span>ASSETS</span><span>INTELLIGENCE</span><span>CHRONICLE</span><span>SETTINGS</span></nav><div className="clock">UTC // T{String(world.turn).padStart(3,'0')} <i/> {link}</div></header>
  <div className="layout">
   <aside className="left">
    <section><h3>THEATRE OVERVIEW <em>01</em></h3><strong className="code">THEATRE-0{world.run_id?'1':'0'}</strong><p>SIMULATION STATUS <b><i className="green"/> {world.run_id?'ACTIVE':'STANDBY'}</b></p><p>SCENARIO SEED <b>{world.seed}</b></p><p>CYCLE <b>{world.turn}</b></p></section>
    <section><h3>REGION INTELLIGENCE <em>02</em></h3><strong>{region?.name||'NO SELECTION'}</strong><p>TERRAIN <b>{region?.terrain.toUpperCase()||'—'}</b></p><p>PROSPERITY <b>{region?region.prosperity.toFixed(1):'—'}</b></p><p>STABILITY <b>{region?region.stability.toFixed(1)+'%':'—'}</b></p><p>CONTROL <b>{factions.find(f=>f.id===region?.owner)?.name||'UNALIGNED'}</b></p></section>
    <section className="system"><h3>SYSTEM STATUS <em>03</em></h3>{['SIMULATION ENGINE','FACTION POLICIES','EVENT CHRONICLE','MODEL PROVIDER'].map((x,i)=><p key={x}>{x}<b>{i===0&&world.run_id?'OPERATIONAL':i===1?'RULE-BASED':i===2&&world.run_id?'RECORDING':'STANDBY'}</b></p>)}</section>
    <footer><i className="green"/> ARES CORE // LOCAL INSTANCE</footer>
   </aside>
   <section className="center">
    <div className="maphead"><b><i/> THEATRE MAP</b><span>GRID 06 × 03　　LAYERS ▾　　−　＋</span></div>
    <div className="map">
     <svg viewBox="0 0 1000 650" preserveAspectRatio="xMidYMid slice" className="terrain">
      <defs><pattern id="g" width="42" height="42" patternUnits="userSpaceOnUse"><path d="M42 0H0V42" fill="none" stroke="#8b969b" strokeOpacity=".13"/></pattern><radialGradient id="v"><stop stopColor="#11191d" stopOpacity=".05"/><stop offset="1" stopColor="#020405" stopOpacity=".9"/></radialGradient></defs>
      <rect width="1000" height="650" fill="#080c0e"/><rect width="1000" height="650" fill="url(#g)"/>
      <g fill="none" stroke="#b3bdc1" strokeOpacity=".2" strokeWidth="1.4"><path d="M-20 160Q120 40 250 130T500 90T760 140T1030 40"/><path d="M-20 180Q120 60 250 150T500 110T760 160T1030 60"/><path d="M-20 200Q120 80 250 170T500 130T760 180T1030 80"/><path d="M-30 470Q120 330 260 430T520 370T780 450T1030 340"/><path d="M-30 495Q120 355 260 455T520 395T780 475T1030 365"/><path d="M-30 520Q120 380 260 480T520 420T780 500T1030 390"/><path d="M120 -20Q220 140 130 310T190 670M145 -20Q245 140 155 310T215 670M850 -20Q730 150 830 320T770 670M875 -20Q755 150 855 320T795 670"/></g>
      <g fill="none" stroke="#d3dadd" strokeOpacity=".13"><path d="M-20 420L160 300 270 350 390 190 520 265 690 130 835 230 1020 90"/><path d="M-20 445L160 325 270 375 390 215 520 290 690 155 835 255 1020 115"/><path d="M-20 470L160 350 270 400 390 240 520 315 690 180 835 280 1020 140"/></g><rect width="1000" height="650" fill="url(#v)"/>
      <g fill="#aab5ba" opacity=".42" fontSize="12" fontFamily="monospace"><text x="20" y="30">A</text><text x="20" y="150">B</text><text x="20" y="270">C</text><text x="20" y="390">D</text><text x="20" y="510">E</text><text x="950" y="30">01</text><text x="950" y="150">02</text><text x="950" y="270">03</text><text x="950" y="390">04</text><text x="950" y="510">05</text></g>
     </svg>
     <div className="sector sa">SECTOR<br/><b>ALPHA</b></div><div className="sector sb">SECTOR<br/><b>BRAVO</b></div><div className="zone">NZ　NO-ENTRY SIMULATION ZONE</div>
     <svg viewBox="0 0 1000 650" className="routes" preserveAspectRatio="none"><path d="M190 180L360 130L500 300L370 470Q345 545 510 560L730 520" fill="none" stroke="#d5dcdf" strokeWidth="2"/><path d="M500 300Q650 260 790 390T730 520" fill="none" stroke="#8f9ba1" strokeDasharray="8 8" strokeWidth="1.5"/></svg>
     {world.regions.map(r=>{const f=factions.find(x=>x.id===r.owner);return <button key={r.id} className={'node '+(selected===r.id?'chosen':'')} style={{left:(12+r.x/5*76)+'%',top:(18+r.y/2*64)+'%','--node':f?.color||'#c0c8cc'} as React.CSSProperties} onClick={()=>setSelected(r.id)} title={r.name}><i/>{selected===r.id&&<label>{r.name}<small>STABILITY {r.stability.toFixed(0)}%</small></label>}</button>})}
     {!world.run_id&&<div className="initialize"><Target size={28}/><b>THEATRE NOT INITIALIZED</b><small>Generate a fictional strategic environment.</small><button onClick={initialize} disabled={busy}>INITIALIZE THEATRE</button></div>}
     <div className="mapfoot">FICTIONAL TERRAIN SIMULATION <span>ABSTRACT GRID COORDINATES</span></div>
    </div>
    <div className="legend"><span><i className="blue"/> FRIENDLY FACTION</span><span><i className="red"/> RIVAL FACTION</span><span><i className="grey"/> UNALIGNED</span><span className="end">TOPOGRAPHY // ENABLED</span></div>
    <div className="bottom">
     <section><h3>MISSION TIMELINE <em>04</em></h3><div className="events">{world.events.slice(-4).reverse().map((e,i)=><div key={i}><i/><small>TURN {e.turn}</small><b>{e.title}</b></div>)}{!world.events.length&&<small>AWAITING SIMULATION EVENTS</small>}</div></section>
     <section><h3>TELEMETRY <em>05</em></h3><div className="chart"><ResponsiveContainer width="100%" height="100%"><AreaChart data={chart}><CartesianGrid stroke="#263036" strokeDasharray="3 4"/><XAxis dataKey="turn" hide/><YAxis domain={[0,100]} hide/><Tooltip contentStyle={{background:'#080c0e',border:'1px solid #344047',fontSize:10}}/><Area dataKey="stability" stroke="#b5c0c4" fill="#b5c0c4" fillOpacity={.1}/><Area dataKey="prosperity" stroke="#9e8c69" fill="transparent"/></AreaChart></ResponsiveContainer></div></section>
    </div>
   </section>
   <aside className="right">
    <section><h3>ASSET REGISTRY <em>06</em></h3>{world.regions.filter(r=>r.owner).slice(0,7).map((r,i)=><div className="asset" key={r.id}><div>{i%2?<Crosshair/>:<Satellite/>}</div><span><b>{i%2?'SENTINEL':'SKYWARD'}-{String(i+1).padStart(2,'0')}</b><small>SIMULATED SENSOR</small><small>REGION // {r.name}</small></span><i className="green"/></div>)}{!world.run_id&&<small>NO SIMULATED ASSETS</small>}</section>
    <section><h3>SENSOR FEED <em>07</em></h3><div className="sensor"><Crosshair size={26}/><small>SIMULATED FEED // NO LIVE INPUT</small></div></section>
    <section><h3>FACTION STATUS <em>08</em></h3>{factions.map(f=><div className="faction" key={f.id}><i style={{background:f.color}}/><span><b>{f.name}</b><small>{f.policy.toUpperCase()} POLICY</small></span><strong>{f.morale.toFixed(0)}%</strong></div>)}{!factions.length&&<small>AWAITING FACTION DATA</small>}</section>
    <section className="control"><h3>SIMULATION COMMAND <em>09</em></h3><label>WORLD SEED <input type="number" value={seed} onChange={e=>setSeed(Number(e.target.value))}/></label><button onClick={initialize} disabled={busy}>INITIALIZE SCENARIO</button><button className="advance" onClick={advance} disabled={!world.run_id||busy}>ADVANCE SIMULATION <Zap size={13}/></button><small>FICTIONAL SANDBOX CONTROLS ONLY</small>{error&&<p className="error">{error}</p>}</section>
   </aside>
  </div>
  <footer className="foot"><span><i className="green"/> ARES CORE NOMINAL</span><span>DETERMINISTIC SIMULATION // SEED {world.seed}</span><span>LOCAL BUILD // v0.2.0</span></footer>
 </main>
}
