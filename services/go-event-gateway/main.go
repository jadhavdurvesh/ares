package main

import (
	"encoding/json"
	"log"
	"net/http"
	"os"
)

type Health struct {
	Service string \`json:"service"\`
	Status  string \`json:"status"\`
}

func main() {
	port := os.Getenv("PORT")
	if port == "" { port = "8081" }
	http.HandleFunc("/health", func(w http.ResponseWriter, _ *http.Request) {
		w.Header().Set("Content-Type", "application/json")
		_ = json.NewEncoder(w).Encode(Health{Service: "ARES event gateway", Status: "scaffold"})
	})
	log.Printf("ARES gateway listening on :%s", port)
	log.Fatal(http.ListenAndServe(":"+port, nil))
}
