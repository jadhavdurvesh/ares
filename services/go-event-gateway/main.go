package main

import (
 "encoding/json"
 "fmt"
 "log"
 "net/http"
 "os"
 "sync"
 "time"
)
type Event struct { ID string `json:"id"`; RunID string `json:"run_id"`; Turn int `json:"turn"`; Category string `json:"category"`; Title string `json:"title"`; Detail string `json:"detail"`; Severity string `json:"severity"`; Timestamp time.Time `json:"timestamp"` }
type Hub struct { mu sync.RWMutex; subscribers map[chan Event]struct{}; sequence uint64 }
func NewHub()*Hub{return &Hub{subscribers:make(map[chan Event]struct{})}}
func(h *Hub)Subscribe()(chan Event,func()){ch:=make(chan Event,32);h.mu.Lock();h.subscribers[ch]=struct{}{};h.mu.Unlock();return ch,func(){h.mu.Lock();if _,ok:=h.subscribers[ch];ok{delete(h.subscribers,ch);close(ch)};h.mu.Unlock()}}
func(h *Hub)Publish(e Event)uint64{h.mu.Lock();defer h.mu.Unlock();h.sequence++;if e.ID==""{e.ID=fmt.Sprintf("evt-%d",h.sequence)};if e.Timestamp.IsZero(){e.Timestamp=time.Now().UTC()};for ch:=range h.subscribers{select{case ch<-e:default:select{case <-ch:default:};select{case ch<-e:default:}}};return h.sequence}
func main(){hub:=NewHub();mux:=http.NewServeMux()
 mux.HandleFunc("/health",func(w http.ResponseWriter,r *http.Request){w.Header().Set("Content-Type","application/json");_ = json.NewEncoder(w).Encode(map[string]any{"service":"ARES event gateway","status":"operational","subscribers":hub.Count()})})
 mux.HandleFunc("/publish",func(w http.ResponseWriter,r *http.Request){if r.Method!=http.MethodPost{http.Error(w,"POST required",405);return};r.Body=http.MaxBytesReader(w,r.Body,1<<20);var e Event;if err:=json.NewDecoder(r.Body).Decode(&e);err!=nil{http.Error(w,"invalid event payload",400);return};if e.Title==""||e.RunID==""{http.Error(w,"run_id and title are required",400);return};seq:=hub.Publish(e);w.Header().Set("Content-Type","application/json");_ = json.NewEncoder(w).Encode(map[string]any{"accepted":true,"sequence":seq})})
 mux.HandleFunc("/stream",func(w http.ResponseWriter,r *http.Request){if r.Method!=http.MethodGet{http.Error(w,"GET required",405);return};flusher,ok:=w.(http.Flusher);if !ok{http.Error(w,"streaming unsupported",500);return};w.Header().Set("Content-Type","text/event-stream");w.Header().Set("Cache-Control","no-cache");w.Header().Set("Connection","keep-alive");ch,unsubscribe:=hub.Subscribe();defer unsubscribe();ticker:=time.NewTicker(20*time.Second);defer ticker.Stop();for{select{case <-r.Context().Done():return;case e,ok:=<-ch:if !ok{return};payload,err:=json.Marshal(e);if err!=nil{continue};_,_=fmt.Fprintf(w,"event: ares-event\ndata: %s\n\n",payload);flusher.Flush();case <-ticker.C:_,_=fmt.Fprint(w,": heartbeat\n\n");flusher.Flush()}}})
 port:=os.Getenv("PORT");if port==""{port="8081"};log.Printf("ARES event gateway listening on :%s",port);log.Fatal(http.ListenAndServe(":"+port,mux))
}
func(h *Hub)Count()int{h.mu.RLock();defer h.mu.RUnlock();return len(h.subscribers)}
