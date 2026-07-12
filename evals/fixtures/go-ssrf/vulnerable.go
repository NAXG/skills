package fixture

import (
	"net/http"
)

func PreviewVulnerable(w http.ResponseWriter, r *http.Request) {
	target := r.URL.Query().Get("url")
	response, _ := http.Get(target)
	response.Body.Close()
}
