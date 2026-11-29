package main
import("errors";"fmt";"sync";"time")
var ErrInvalidEvent=errors.New("event requires run_id and title")
const historyLimit=512
const subscriberBuffer=64
type Event struct{Sequence uint64 `json:"sequence"`;ID string `json:"id"`;RunID string `json:"run_id"`;Turn int `json:"turn"`;Category string `json:"category"`;Title string `json:"title"`;Detail string `json:"detail"`;Severity string `json:"severity"`;Timestamp time.Time `json:"timestamp"`}
func(e Event)validate()error{if e.RunID==""||e.Title==""||e.Turn<0{return ErrInvalidEvent};return nil}
type subscriber struct{ch chan Event}
type Hub struct{mu sync.RWMutex;subs map[uint64]*subscriber;history []Event;nextID,sequence,totalEvents,totalDrops uint64;historyCap,buffer int}
type HubStats struct{Subscribers int `json:"subscribers"`;HistorySize int `json:"history_size"`;Sequence uint64 `json:"sequence"`;TotalEvents uint64 `json:"total_events"`;TotalDrops uint64 `json:"total_drops"`}
func NewHub()*Hub{return NewHubWithLimits(historyLimit,subscriberBuffer)}
func NewHubWithLimits(historyCap,buffer int)*Hub{if historyCap<1{historyCap=historyLimit};if buffer<1{buffer=subscriberBuffer};return &Hub{subs:map[uint64]*subscriber{},history:make([]Event,0,historyCap),historyCap:historyCap,buffer:buffer}}
func(h *Hub)Publish(e Event)(Event,error){if err:=e.validate();err!=nil{return Event{},err};h.mu.Lock();defer h.mu.Unlock();h.sequence++;e.Sequence=h.sequence;e.ID=fmt.Sprintf("ares-%d",h.sequence);if e.Timestamp.IsZero(){e.Timestamp=time.Now().UTC()}else{e.Timestamp=e.Timestamp.UTC()};h.history=append(h.history,e);if len(h.history)>h.historyCap{h.history=append([]Event(nil),h.history[len(h.history)-h.historyCap:]...)};h.totalEvents++;for _,s:=range h.subs{select{case s.ch<-e:default:select{case <-s.ch:h.totalDrops++;default:};select{case s.ch<-e:default:h.totalDrops++}}};return e,nil}
func(h *Hub)Subscribe()(<-chan Event,func()){h.mu.Lock();h.nextID++;id:=h.nextID;s:=&subscriber{ch:make(chan Event,h.buffer)};h.subs[id]=s;h.mu.Unlock();var once sync.Once;cancel:=func(){once.Do(func(){h.mu.Lock();defer h.mu.Unlock();if current,ok:=h.subs[id];ok{delete(h.subs,id);close(current.ch)}})};return s.ch,cancel}
func(h *Hub)Recent(after uint64,limit int)[]Event{h.mu.RLock();defer h.mu.RUnlock();if limit<=0||limit>h.historyCap{limit=h.historyCap};out:=make([]Event,0,limit);for _,e:=range h.history{if e.Sequence>after{out=append(out,e)}};if len(out)>limit{out=out[len(out)-limit:]};return out}
func(h *Hub)Stats()HubStats{h.mu.RLock();defer h.mu.RUnlock();return HubStats{len(h.subs),len(h.history),h.sequence,h.totalEvents,h.totalDrops}}
