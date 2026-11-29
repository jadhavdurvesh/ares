export type Region={id:string;name:string;terrain:string;x:number;y:number;prosperity:number;stability:number;owner:string|null;resources:Record<string,number>}
export type Faction={id:string;name:string;color:string;doctrine:string;resources:Record<string,number>;morale:number;influence:number;score:number;policy:string}
export type SimEvent={turn:number;kind:string;title:string;description:string;faction_id:string|null;region_id:string|null}
export type World={run_id:string;seed:number;turn:number;status:string;regions:Region[];factions:Faction[];events:SimEvent[];metrics:Record<string,number[]>}
