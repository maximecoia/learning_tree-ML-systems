#!/bin/bash
# monitoring.sh: the twelve metrics of the subject, broadcast by wall.
# Every value comes from a command and an awk filter, never from /proc.

arch=$(uname -a)
pcpu=$(lscpu | awk -F: '/^Socket\(s\)/ {gsub(/ /, "", $2); print $2}')
vcpu=$(nproc)
mem_total=$(free -m | awk '/^Mem:/ {print $2}')
mem_used=$(free -m | awk '/^Mem:/ {print $3}')
mem_pct=$(awk -v u="$mem_used" -v t="$mem_total" 'BEGIN {printf "%.2f", u * 100 / t}')
disk_used=$(df -m | awk '/^\/dev\// && $6 != "/boot" {s += $3} END {print s}')
disk_total=$(df -m | awk '/^\/dev\// && $6 != "/boot" {s += $2} END {print s}')
disk_total_g=$(awk -v t="$disk_total" 'BEGIN {printf "%d", t / 1024}')
disk_pct=$(awk -v u="$disk_used" -v t="$disk_total" 'BEGIN {printf "%d", u * 100 / t}')
cpu_idle=$(top -bn1 | awk -F'[ ,]+' '/^%Cpu/ {for (i = 1; i <= NF; i++) if ($i == "id") print $(i - 1)}')
cpu_load=$(awk -v i="$cpu_idle" 'BEGIN {printf "%.1f", 100 - i}')
boot=$(who -b | awk '{print $3 " " $4}')
lvm=$(lsblk | awk '$6 == "lvm" {n++} END {print (n > 0) ? "yes" : "no"}')
tcp=$(ss -ta | awk '$1 == "ESTAB" {n++} END {print n + 0}')
users=$(who | wc -l | tr -d ' ')
ipv4=$(hostname -I | awk '{print $1}')
mac=$(ip link | awk '/link\/ether/ {print $2; exit}')
sudo_cmd=$(journalctl _COMM=sudo | grep -c COMMAND)

wall "	#Architecture: $arch
	#CPU physical : $pcpu
	#vCPU : $vcpu
	#Memory Usage: $mem_used/${mem_total}MB ($mem_pct%)
	#Disk Usage: $disk_used/${disk_total_g}Gb ($disk_pct%)
	#CPU load: $cpu_load%
	#Last boot: $boot
	#LVM use: $lvm
	#Connections TCP : $tcp ESTABLISHED
	#User log: $users
	#Network: IP $ipv4 ($mac)
	#Sudo : $sudo_cmd cmd"
