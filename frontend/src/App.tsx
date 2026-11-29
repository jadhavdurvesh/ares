import {useState} from 'react'
import {Activity,BrainCircuit,Globe2,Network,Shield} from 'lucide-react'
import StrategyPanel from './StrategyPanel'
import GeopoliticsPanel from './GeopoliticsPanel'
import LegionPanel from './LegionPanel'
import ChroniclePanel from './ChroniclePanel'
import {Archive} from 'lucide-react'
import AtlasPanel from './AtlasPanel'
type View='theatre'|'strategy'|'world'|'legion'|'chronicle'|'atlas'
export default function App(){
 const [view,setView]=useState<View>('world')
 return <main className="ops">
  <header className="top"><div className="brand"><span className="crest">A</span><div><b>ARES <i>COMMAND</i></b><small>AUTONOMOUS STRATEGIC SIMULATION</small></div></div><nav><button className={view==='theatre'?'nav-active':''} onClick={()=>setView('theatre')}><Globe2 size={12}/> THEATRE</button><button className={view==='strategy'?'nav-active':''} onClick={()=>setView('strategy')}><Shield size={12}/> NATIONAL SYSTEMS</button><button className={view==='world'?'nav-active':''} onClick={()=>setView('world')}><Network size={12}/> OLYMPUS WORLD</button><button className={view==='legion'?'nav-active':''} onClick={()=>setView('legion')}><BrainCircuit size={12}/> LEGION AI</button><button className={view==='chronicle'?'nav-active':''} onClick={()=>setView('chronicle')}><Archive size={12}/> CHRONICLE</button><button className={view==='atlas'?'nav-active':''} onClick={()=>setView('atlas')}><Globe2 size={12}/> ATLAS</button></nav><div className="clock"><i/> SIMULATION LINK</div></header>
  {view==='atlas'?<AtlasPanel/>:view==='world'?<GeopoliticsPanel/>:view==='strategy'?<StrategyPanel/>:view==='legion'?<LegionPanel/>:view==='chronicle'?<ChroniclePanel/>:<div className="theatre-placeholder"><Activity size={24}/><b>THEATRE MAP</b><p>The original regional sandbox remains available through the simulation API.</p><button onClick={()=>setView('world')}>OPEN OLYMPUS WORLD</button></div>}
  <footer className="foot"><span><i className="green"/> ARES CORE NOMINAL</span><span>FICTIONAL STRATEGIC SIMULATION</span><span>v0.5.0 // LEGION</span></footer>
 </main>
}
