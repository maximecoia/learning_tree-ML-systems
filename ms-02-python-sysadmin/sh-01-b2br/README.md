*This activity has been created as part of the 42 curriculum by mcoia.*

# Born2beRoot

> **About this folder.** The project was validated at 42 on a virtual machine
> built on a campus computer. Its disk lives in that computer's `goinfre`, the
> local storage of the campus workstations, and never leaves the campus. The
> same server was rebuilt here, step by step, on my own Mac, in UTM on Apple
> silicon. The files below come from that rebuild: they show the configuration
> the campus machine also runs, but `signature.txt` is the signature of the
> Mac's disk, not of the disk that was evaluated.

## Description

Born2beRoot is a first system administration project. It builds a small
server by hand inside a virtual machine: a minimal Debian 13 for arm64 with
no graphical interface, encrypted partitions under LVM, SSH on port 4242, a
firewall that opens nothing else, a strict sudo policy, a strong password
policy, and a monitoring script broadcast to the console at boot and every
ten minutes.

## Project description

**Operating system.** Debian stable was chosen over Rocky Linux. The subject
recommends it for a first administration project, its installer sets up LUKS
and LVM in a few screens, and its documentation is the widest. Rocky matches
what many companies run, but it brings SELinux and firewalld, which are harder
to configure on a first server.

**Partitions.** The 20 GB disk holds an EFI partition and a plain `/boot`,
because the boot loader must read the kernel before any passphrase is asked.
Everything else lives in one partition encrypted with LUKS. Inside it, the
LVM volume group `mcoia42-vg` holds three logical volumes: root, swap and
home. LVM lets a volume grow later without repartitioning the disk.

**Security policy.** The password policy is set in `login.defs` and in
`pwquality.conf`: a password expires after 30 days, cannot be changed again
within 2 days, and warns 7 days ahead. It needs at least 10 characters with
an uppercase letter, a lowercase letter and a digit, no more than 3 identical
characters in a row, no username, and 7 characters that differ from the old
one. The same rules apply to root. sudo is configured in
`/etc/sudoers.d/sudo_config`: three tries, a custom error message, every
command and its input and output logged under `/var/log/sudo`, a mandatory
TTY, and a restricted path. The user `mcoia` belongs to the `sudo` and
`user42` groups.

**Services.** Only SSH and UFW are installed on top of the base system. SSH
listens on port 4242 and refuses root logins. UFW denies every incoming
connection except port 4242. Two cron lines run `monitoring.sh` as root, once
at boot and then every ten minutes, and `wall` prints its report on the
console.

### Debian vs Rocky Linux

Debian is a community distribution that uses apt and dpkg and releases about
every two years. Rocky Linux rebuilds Red Hat Enterprise Linux, uses dnf and
rpm, and follows its ten-year support cycle.

### AppArmor vs SELinux

AppArmor confines programs with profiles written against file paths, and it is
the default on Debian. SELinux labels every file and process and decides from
those labels: finer grained, and harder to read and to debug.

### UFW vs firewalld

UFW is a short front end to netfilter, with one static rule per line. firewalld
groups rules into zones and changes them at runtime without a restart, and it
is the default on Red Hat systems.

### VirtualBox vs UTM

VirtualBox, from Oracle, runs x86 guests on x86 hosts and is the hypervisor
used on campus. UTM is a macOS front end to QEMU, and it virtualizes arm64
guests on Apple silicon. This machine runs in UTM on a Mac with an M-series
chip.

## Files in this folder

| File | What it shows |
|---|---|
| `lsblk.txt` | The partitions: EFI, `/boot`, then LUKS with three LVM volumes inside |
| `sudo_config` | The sudo policy, `/etc/sudoers.d/sudo_config` |
| `sshd_config` | SSH on port 4242, root login refused |
| `ufw_status.txt` | The firewall: everything denied but 4242 |
| `groups.txt` | `mcoia` in the `sudo` and `user42` groups |
| `login.defs` | Password expiry: 30 days, 2 days minimum, warned 7 days ahead |
| `pwquality.conf` | Password strength rules |
| `crontab.txt` | root's two cron lines for the monitoring script |
| `monitoring.sh` | The script `wall` broadcasts at boot and every ten minutes |
| `signature.txt` | The SHA-1 of the Mac's virtual disk |

## Instructions

Open the virtual machine in UTM and start it. Unlock the disk with the LUKS
passphrase, then log in as `mcoia`. From the host, `ssh mcoia@<ip> -p 4242`
opens a session; `hostname -I` inside the machine gives the address. The
monitoring script runs from root's crontab at boot and every ten minutes,
and `sudo systemctl stop cron` interrupts it without editing it. To evaluate the
machine, clone it first: starting the original disk would change its
signature.

## Resources

- The Debian Administrator's Handbook, https://debian-handbook.info/
- Debian wiki pages on LUKS, LVM and UFW, https://wiki.debian.org/
- `man sudoers`, `man sshd_config`, `man login.defs`, `man pam_pwquality`,
  `man ufw`, `man crontab`, `man wall`

AI was used as a tutor, as a complement to my peers. I asked my peers first,
and turned to AI to go further or when they could not answer me: to
understand a command or a configuration option, to see why the subject asks
for it, or to find where an error came from. Everything in this project was
written and done by me: the installation, the partitioning, every
configuration file, the monitoring script and every command typed on the
virtual machine.
