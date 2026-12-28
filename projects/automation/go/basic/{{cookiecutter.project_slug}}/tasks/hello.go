// Package tasks holds the work the automation runs.
package tasks

import (
	"errors"
	"strings"
)

// Hello greets name and refuses a blank one.
func Hello(name string) (string, error) {
	name = strings.TrimSpace(name)

	if name == "" {
		return "", errors.New("name is required")
	}

	return "hello, " + name, nil
}
