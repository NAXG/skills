package fixture

import (
	"errors"
	"net/http"
	"net/url"
)

func PreviewSafe(w http.ResponseWriter, r *http.Request) error {
	target, err := url.Parse(r.URL.Query().Get("url"))
	if err != nil || target.Scheme != "https" || target.Hostname() != "images.example.com" {
		return errors.New("invalid preview URL")
	}
	response, err := http.Get(target.String())
	if err != nil {
		return err
	}
	return response.Body.Close()
}
