import {useState} from 'react'
import {Activity,BrainCircuit,Globe2,Network,Shield} from 'lucide-react'
import StrategyPanel from './StrategyPanel'
import GeopoliticsPanel from './GeopoliticsPanel'
import LegionPanel from './LegionPanel'
type View='theatre'|'strategy'|'world'|'legion'
export default function App(){
 const [view,setView]=useState<View>('world')
 return <main className="ops">
  <header className="top"><div className="brand"><span className="crest">A</span><div><b>ARES <i>COMMAND</i></b><small>AUTONOMOUS STRATEGIC SIMULATION</small></div></div><nav><button className={view==='theatre'?'nav-active':''} onClick={()=>setView('theatre')}><Globe2 size={12}/> THEATRE</button><button className={view==='strategy'?'nav-active':''} onClick={()=>setView('strategy')}><Shield size={12}/> NATIONAL SYSTEMS</button><button className={view==='world'?'nav-active':''} onClick={()=>setView('world')}><Network size={12}/> OLYMPUS WORLD</button><button className={view==='legion'?'nav-active':''} onClick={()=>setView('legion')}><BrainCircuit size={12}/> LEGION AI</button><span>CHRONICLE</span></nav><div className="clock"><i/> SIMULATION LINK</div></header>
  {view==='world'?<GeopoliticsPanel/>:view==='strategy'?<StrategyPanel/>:view==='legion'?<LegionPanel/>:<div className="theatre-placeholder"><Activity size={24}/><b>THEATRE MAP</b><p>The original regional sandbox remains available through the simulation API.</p><button onClick={()=>setView('world')}>OPEN OLYMPUS WORLD</button></div>}
  <footer className="foot"><span><i className="green"/> ARES CORE NOMINAL</span><span>FICTIONAL STRATEGIC SIMULATION</span><span>v0.5.0 // LEGION</span></footer>
 </main>
}
