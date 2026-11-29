import {useState} from 'react'
import {Activity,Globe2,Network,Shield} from 'lucide-react'
import StrategyPanel from './StrategyPanel'
import GeopoliticsPanel from './GeopoliticsPanel'
type View='theatre'|'strategy'|'world'
export default function App(){
 const [view,setView]=useState<View>('world')
 return <main className="ops">
  <header className="top"><div className="brand"><span className="crest">A</span><div><b>ARES <i>COMMAND</i></b><small>AUTONOMOUS STRATEGIC SIMULATION</small></div></div><nav><button className={view==='theatre'?'nav-active':''} onClick={()=>setView('theatre')}><Globe2 size={12}/> THEATRE</button><button className={view==='strategy'?'nav-active':''} onClick={()=>setView('strategy')}><Shield size={12}/> NATIONAL SYSTEMS</button><button className={view==='world'?'nav-active':''} onClick={()=>setView('world')}><Network size={12}/> OLYMPUS WORLD</button><span>LEGION</span><span>CHRONICLE</span></nav><div className="clock"><i/> SIMULATION LINK</div></header>
  {view==='world'?<GeopoliticsPanel/>:view==='strategy'?<StrategyPanel/>:<div className="theatre-placeholder"><Activity size={24}/><b>THEATRE MAP</b><p>The original regional sandbox remains available through the simulation API. OLYMPUS is the active geopolitical world module.</p><button onClick={()=>setView('world')}>OPEN OLYMPUS WORLD</button></div>}
  <footer className="foot"><span><i className="green"/> ARES CORE NOMINAL</span><span>FICTIONAL STRATEGIC SIMULATION</span><span>v0.4.0 // OLYMPUS</span></footer>
 </main>
}
