#!/usr/bin/env bash

set -e

echo "Installing ThinkTemp..."

sudo ln -s "$(pwd)/src/thinktemp" /usr/local/bin/thinktemp
sudo chmod +x /usr/local/bin/thinktemp

echo "Installation complete."
echo "Run with: sudo thinktemp"
