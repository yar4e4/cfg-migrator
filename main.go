package main

import (
	"fmt"
	"os"

	"gopkg.in/yaml.v3"
)

// OldConfig — структура старой версии конфига
type OldConfig struct {
	Version string `yaml:"version"`
	Address string `yaml:"address"`
	Port    int    `yaml:"port"`
	Debug   bool   `yaml:"debug"`
}

// NewConfig — структура новой версии
type NewConfig struct {
	Version  string `yaml:"version"`
	Host     string `yaml:"host"`
	Port     int    `yaml:"port"`
	LogLevel string `yaml:"log_level"`
}

func main() {
	if len(os.Args) != 3 {
		fmt.Fprintln(os.Stderr, "Usage: migrator <old-config.yaml> <new-config.yaml>")
		os.Exit(1)
	}

	oldPath := os.Args[1]
	newPath := os.Args[2]

	data, err := os.ReadFile(oldPath)
	if err != nil {
		fmt.Fprintf(os.Stderr, "Cannot read old config %s: %v\n", oldPath, err)
		os.Exit(1)
	}

	var old OldConfig
	if err := yaml.Unmarshal(data, &old); err != nil {
		fmt.Fprintf(os.Stderr, "Cannot parse old YAML: %v\n", err)
		os.Exit(1)
	}

	newCfg := NewConfig{
		Version:  "2.0",
		Host:     old.Address,
		Port:     old.Port,
		LogLevel: "info",
	}

	if old.Debug {
		newCfg.LogLevel = "debug"
	}

	output, err := yaml.Marshal(newCfg)
	if err != nil {
		fmt.Fprintf(os.Stderr, "Cannot marshal new config: %v\n", err)
		os.Exit(1)
	}

	if err := os.WriteFile(newPath, output, 0644); err != nil {
		fmt.Fprintf(os.Stderr, "Cannot write new config %s: %v\n", newPath, err)
		os.Exit(1)
	}

	fmt.Printf("Migration completed. New config saved to: %s\n", newPath)
}
