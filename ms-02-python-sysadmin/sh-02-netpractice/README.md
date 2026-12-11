*This activity has been created as part of the 42 curriculum by mcoia.*

# NetPractice

## Description

NetPractice is the networking project of the 42 Common Core. It runs in a
web page, not in an editor. Each of its ten levels shows a small network
that does not work yet: hosts, switches, routers, and sometimes the
Internet. Grey fields are fixed. White fields are left to the student.

The goal of each level is written at the top of the page, for example
"host A needs to communicate with host B". A level is solved when every
goal passes. There is no code to write. Everything is done by hand:

- choosing IPv4 addresses that are valid and free;
- choosing subnet masks, in dotted form or as a CIDR prefix;
- splitting one address block into subnets that do not overlap;
- setting the default gateway of each host;
- writing the routing tables of hosts and routers.

The values of every level are generated from the login, so two students
never get the same numbers.

The ten exported configurations, `level1.json` to `level10.json`, were handed
in on the school's Git server. They are not copied here: their values are
generated from the login, so they only mean something next to the levels
they answer. This folder keeps the README, which explains the project, how a
level is solved, and what the defense draws.

## Instructions

### Running the training interface

1. Download the archive attached to the activity page on the intra, then
   extract it in any folder.
2. From that folder, run:

   ```bash
   ./run.sh
   ```

   The script starts a local web server and opens the training page in the
   default browser.
3. If `run.sh` does not work, start the server by hand. Browsers refuse to
   load the pages straight from the disk, so a local server is required:

   ```bash
   python3 -m http.server 49242
   ```

   Then open `http://localhost:49242`. Any free port works.

### Training and evaluation

- **Training tab:** enter the intra login, `mcoia`. The levels are generated
  from it, and the same login always gives the same levels.
- **Evaluation tab:** generates random levels, as used during the defense.

### Solving a level

1. Start from the grey fields. A fixed value is an anchor, and the rest is
   computed around it.
2. Fill the white fields.
3. Press `Check again`.
4. If a goal fails, read the log at the bottom of the page. It follows the
   packet hop by hop and names the step that failed: a wrong address, a
   missing route, a gateway nobody owns.
5. When every goal passes, the `Next level` button appears.

### Exporting and submitting

Before leaving a level, press `Get my config`. The browser downloads
`levelN.json` for that level.

Submission: the ten exported files, `level1.json` to `level10.json`, must be
placed at the root of the Git repository, with their original names, next
to this README.

During the defense, three random levels between 6 and 10 are solved again in
front of the evaluator, in a limited time. No external tool is allowed,
except a simple calculator such as `bc`.

## The ten levels

| Level | What it asks |
|:---:|:---|
| 1 | Two pairs of hosts, one cable each. Put each pair in the same network. |
| 2 | Fix an invalid mask and reserved addresses, then match the masks. |
| 3 | Three hosts on one switch, so one shared subnet. |
| 4 | A router joins the switch. Its subnet must fit in the free range left by the fixed ones. |
| 5 | Two hosts behind one router. Each host needs a gateway on its own side. |
| 6 | Reach the Internet. The Internet also needs a route back to the host's network. |
| 7 | Two routers in a row. One block is cut into small `/30` links. |
| 8 | One public `/26` block cut in three subnets, with routes on both routers. |
| 9 | The whole network: many hosts, two routers, the Internet, several goals. |
| 10 | A network that almost works. Find and fix the wrong fields. |

## How the levels are solved

The randomness of NetPractice only changes numbers. The map, which fields
are grey, which are white, and the trap planted in each level never move.
So a level is not discovered at the defense, it is recognised: the same map
with other numbers. The rules below were checked against the official
simulator, version 1.9, on 2,500 random draws per level, 25,000 in all.
Every draw solved by the rules passed; every starting state failed.

**Nine patterns cover every level.**

1. **Start from the grey fields.** A fixed value is an anchor, and every
   other field is computed around it.
2. **A fixed gateway names an interface.** If a host must go through `x`,
   the router interface on its cable must be `x`. Levels 8, 9 and 10.
3. **One cable or one switch is one block.** Same network bits, different
   host bits.
4. **The interfaces of one router never overlap.** Two blocks that touch are
   refused.
5. **A host needs one route:** `default` towards the router address on its
   own cable.
6. **A router leaves through `default` towards the Internet**, and holds
   precise routes to the networks hidden behind the other router.
7. **Only the first matching route counts.** The order of the lines matters:
   on level 9, putting `default` first on R1 breaks three goals.
8. **The Internet only knows public addresses.** It drops `10.x`,
   `172.16` to `172.31` and `192.168`, and it needs a route back to the
   host's network. A `default` route on the Internet is ignored.
9. **The free gap.** Two fixed blocks leave a range between them, and the
   missing network goes in that gap. Levels 4 and 10.

Forbidden everywhere: a byte above 255, a first byte of 127 or above 223,
the network address, the broadcast address, and a mask that is not a run of
1 bits followed by 0 bits. Between two routers, a `/30` is the natural link:
exactly two usable addresses.

### What the defense draws

The evaluation tab has no login: its numbers are pure chance. It hands out
three different levels between 6 and 10. The draw is
`Math.round(6 + 4 * Math.random())`, so the rounding makes 6 and 10 half as
likely as the others:

| Level | Chance to be among the three |
|:---:|:---:|
| 6 | 44 % |
| 7 | 71 % |
| 8 | 71 % |
| 9 | 71 % |
| 10 | 44 % |

Levels 1 to 5 never come up at the defense. They are where the rules are
learned.

## Resources

### Concepts studied

**TCP/IP addressing.** An IPv4 address is 32 bits, written as four bytes
from 0 to 255, such as `192.168.1.10`. Part of it names the network, the
rest names the host inside that network. Some ranges are reserved:
`127.0.0.0/8` is loopback, and `10.0.0.0/8`, `172.16.0.0/12` and
`192.168.0.0/16` are private. A private address is not routed on the
Internet.

**Subnet masks.** A subnet mask is a run of 1 bits followed by 0 bits. The
1 bits cover the network part. `/26` means 26 bits set, so
`255.255.255.192`. The network address is the IP AND the mask, with every
host bit at 0. The broadcast address has every host bit at 1. Neither can be
given to a host. A `/n` block holds `2^(32 - n)` addresses, two fewer usable.
In the last byte, the block size is `256` minus the mask byte:

| Prefix | Mask | Block size | Usable hosts |
|:---:|:---:|:---:|:---:|
| `/24` | `255.255.255.0` | 256 | 254 |
| `/25` | `255.255.255.128` | 128 | 126 |
| `/26` | `255.255.255.192` | 64 | 62 |
| `/27` | `255.255.255.224` | 32 | 30 |
| `/28` | `255.255.255.240` | 16 | 14 |
| `/29` | `255.255.255.248` | 8 | 6 |
| `/30` | `255.255.255.252` | 4 | 2 |

A `/30` is the usual choice for a link between two routers: it has exactly
two usable addresses.

**Default gateways and routing.** A host compares the destination with its
own network, using its mask. Same network: it delivers directly. Other
network: it sends the packet to its default gateway, the router interface on
its own cable. A router reads its routing table to choose the next hop.
Real routers pick the most specific matching route. In the NetPractice
simulator, the order of the lines also matters: the first route that matches
is used.

**Routers and switches.** A switch works inside one network. It forwards
frames by MAC address and never changes the IP part, so every host plugged
into it shares one subnet. A router joins different networks. Each of its
interfaces sits in its own subnet, and those subnets must not overlap.

**OSI layers.** Layer 1 is the physical link, cables and signals. Layer 2 is
data link: frames, MAC addresses, switches. Layer 3 is network: IP
addresses, packets, routers. Layer 4 is transport: TCP, UDP and ports.
Layers 5 to 7 hold sessions, encoding and applications such as HTTP or SSH.
NetPractice lives almost entirely in layer 3.

### References

- [RFC 791, Internet Protocol](https://www.rfc-editor.org/rfc/rfc791)
- [RFC 4632, Classless Inter-Domain Routing](https://www.rfc-editor.org/rfc/rfc4632)
- [RFC 1918, Address Allocation for Private Internets](https://www.rfc-editor.org/rfc/rfc1918)
- [RFC 6890, Special-Purpose IP Address Registries](https://www.rfc-editor.org/rfc/rfc6890)
- [Cisco, IP Addressing and Subnetting for New Users](https://www.cisco.com/c/en/us/support/docs/ip/routing-information-protocol-rip/13788-3.html)
- [Cloudflare, What is routing?](https://www.cloudflare.com/learning/network-layer/what-is-routing/)
- [Cloudflare, What is a network switch?](https://www.cloudflare.com/learning/network-layer/what-is-a-network-switch/)
- [Cloudflare, What is the OSI model?](https://www.cloudflare.com/learning/ddos/glossary/open-systems-interconnection-model-osi/)
