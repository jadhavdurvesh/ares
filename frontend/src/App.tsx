import {useState} from 'react'
import {Activity,Globe2,Shield} from 'lucide-react'
import StrategyPanel from './StrategyPanel'

export default function App(){
 const [view,setView]=useState<'theatre'|'strategy'>('strategy')
 return <main className="ops">
  <header className="top"><div className="brand"><span className="crest">A</span><div><b>ARES <i>COMMAND</i></b><small>AUTONOMOUS STRATEGIC SIMULATION</small></div></div><nav><button className={view==='theatre'?'nav-active':''} onClick={()=>setView('theatre')}><Globe2 size={12}/> THEATRE</button><button className={view==='strategy'?'nav-active':''} onClick={()=>setView('strategy')}><Shield size={12}/> STRATEGIC ENVIRONMENT</button><span>LEGION</span><span>ORACLE</span><span>CHRONICLE</span></nav><div className="clock"><i/> SIMULATION LINK</div></header>
  {view==='strategy'?<StrategyPanel/>:<div className="theatre-placeholder"><Activity size={24}/><b>THEATRE MAP</b><p>Existing regional sandbox is available through the simulation API. Strategic environment is the active v0.3 command module.</p><button onClick={()=>setView('strategy')}>OPEN STRATEGIC ENVIRONMENT</button></div>}
  <footer className="foot"><span><i className="green"/> ARES CORE NOMINAL</span><span>FICTIONAL STRATEGIC SIMULATION</span><span>v0.3.0 // LEGION</span></footer>
 </main>
}
