package main

import (
	"flag"
	"fmt"
	"os"

	"{{ cookiecutter.__domain }}/{{ cookiecutter.__owner }}/{{ cookiecutter.project_slug }}/tasks"
)

func main() {
	name := flag.String("name", "world", "who to greet")
	flag.Parse()

	message, err := tasks.Hello(*name)
	if err != nil {
		fmt.Fprintln(os.Stderr, err)
		os.Exit(1)
	}

	fmt.Println(message)
}
