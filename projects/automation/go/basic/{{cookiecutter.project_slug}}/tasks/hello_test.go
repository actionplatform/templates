package tasks

import "testing"

func TestHello(t *testing.T) {
	message, err := Hello("Ana")
	if err != nil {
		t.Fatal(err)
	}

	if message != "hello, Ana" {
		t.Fatalf("got %q", message)
	}
}

func TestHelloRefusesBlankName(t *testing.T) {
	if _, err := Hello("  "); err == nil {
		t.Fatal("expected an error")
	}
}
