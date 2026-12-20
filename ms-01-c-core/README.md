<!-- Généré par carte_phases.py. Ne pas éditer à la main. -->

# Phase 1: The graded C of the common core

`ms-01-c-core` · school milestones 1 to 3 · 4 sub-modules, 4 written · 4 projects

The four graded C projects of the school's common core. C sits under everything this road ends on: llama.cpp, the CUDA kernels, the inference engine of phase 7. These projects make memory, pointers and the cost of an algorithm concrete before any of that.

**Skills this phase builds**

- Manual memory management, with leaks ruled out by valgrind
- A reusable library that passes the school's norm
- Algorithm cost measured rather than guessed

**Done when.** The campus intra validates libft, ft_printf, get_next_line and push_swap.

| Sub-module | Layer | What it covers | Where the work is |
|---|---|---|---|
| `c-01-libft` | imposed | Write a static C library whose every function honours the exact contract of the libc | [c-01-libft](c-01-libft) · 1 project |
| `c-02-printf` | imposed | Write a variadic formatter whose output matches the libc's, conversion by conversion | [c-02-printf](c-02-printf) · 1 project |
| `c-03-gnl` | imposed | Read a stream line by line with state that survives between calls, from a file as from standard input, and without leaking | [c-03-gnl](c-03-gnl) · 1 project |
| `c-04-pushswap` | imposed | Sort under a constrained set of operations with four strategies of distinct complexity classes, and defend each one's class by measurement | [c-04-pushswap](c-04-pushswap) · 1 project |

Rows follow the order of the work; paused work comes after it, then work done alongside the sequence. Every English sentence on this page is translated from the curriculum's French and stored with a fingerprint of its source, so a changed source stops the page from being rebuilt.

## Reading

What each sub-module points at, straight from the curriculum. Links only: why a given one is there is written in French, next to the curriculum itself, and translating it would put the same sentence in two places waiting to disagree. A sub-module absent from this table has nothing declared yet, and a resource that lives in a repository you cannot open is left out rather than linked to a 404.

| Sub-module | Points at |
|---|---|
| `c-01-libft` | [42 subject, libft](https://projects.intra.42.fr/projects/libft) · assignment<br>[man 3 string](https://man7.org/linux/man-pages/man3/string.3.html) · docs<br>[man 3 malloc](https://man7.org/linux/man-pages/man3/malloc.3.html) · docs |
| `c-02-printf` | [42 subject, ft_printf](https://projects.intra.42.fr/projects/ft_printf) · assignment<br>[man 3 printf](https://man7.org/linux/man-pages/man3/printf.3.html) · docs<br>[man 3 stdarg](https://man7.org/linux/man-pages/man3/stdarg.3.html) · docs<br>[C11, draft N1570](https://www.open-std.org/jtc1/sc22/wg14/www/docs/n1570.pdf) · docs<br>[Chris Lattner, What Every C Programmer Should Know About Undefined Behavior](https://blog.llvm.org/2011/05/what-every-c-programmer-should-know.html) · article<br>[Oceano, Let's build a mini printf function](https://www.youtube.com/watch?v=byRw36Y3Hjs) · video<br>[Ben Eater, Twos complement: Negative numbers in binary](https://www.youtube.com/watch?v=4qH4unVtJkE) · video<br>[cppreference, Implicit conversions](https://en.cppreference.com/c/language/conversion) · docs<br>[Tripouille/printfTester](https://github.com/Tripouille/printfTester) · repo<br>[Python Tutor, C Tutor, step-by-step visualizer](https://pythontutor.com/c.html) · docs<br>[Chris Wellons, Let's implement buffered, formatted output](https://nullprogram.com/blog/2023/02/13/) · article<br>[Apple, Writing ARM64 code for Apple platforms](https://developer.apple.com/documentation/xcode/writing-arm64-code-for-apple-platforms) · docs<br>[Jim Cownie, CPU fun: What About ...?](https://cpufun.substack.com/p/what-about-) · article |
| `c-03-gnl` | [42 subject, get_next_line](https://projects.intra.42.fr/projects/get_next_line) · assignment<br>[man 2 read](https://man7.org/linux/man-pages/man2/read.2.html) · docs<br>[man 2 open](https://man7.org/linux/man-pages/man2/open.2.html) · docs<br>[fasterthanli.me, Reading files the hard way, part 1](https://fasterthanli.me/series/reading-files-the-hard-way/part-1) · article<br>[Oceano, get_next_line explained, 36-minute video](https://www.youtube.com/watch?v=8E9siq7apUU) · video<br>[CMU 18-213, System-Level I/O, lecture 19, spring 2026](https://www.cs.cmu.edu/afs/cs/academic/class/18213-s26/www/lectures/19-io.pdf) · course<br>[codequoi, Handling a file through its descriptor in C](https://www.codequoi.com/manipuler-un-fichier-a-laide-de-son-descripteur-en-c/) · article<br>[codequoi, Local, global and static variables in C](https://www.codequoi.com/variables-locales-globales-statiques-en-c/) · article<br>[Tripouille/gnlTester](https://github.com/Tripouille/gnlTester) · repo<br>[Valgrind FAQ 5.2, definitely lost and still reachable](https://valgrind.org/docs/manual/faq.html#faq.deflost) · docs<br>[Kamal Marhubi, Segfaults are our friends and teachers](https://kamalmarhubi.com/blog/2016/04/25/segfaults-are-our-friends-and-teachers/) · article<br>[LLVM Discourse, Leak Sanitizer unable to detect leak for global dynamic variables](https://discourse.llvm.org/t/leak-sanitizer-unable-to-detect-leak-for-global-dynamic-variables-some-exceptional-cases/83199) · article<br>[mina86, Is Ctrl+D really like Enter?](https://mina86.com/2025/is-ctrl-d-really-like-enter/) · article |
| `c-04-pushswap` | [42 subject, push_swap](https://projects.intra.42.fr/projects/push_swap) · assignment<br>[man 3 strtol](https://man7.org/linux/man-pages/man3/strtol.3.html) · docs<br>[Princeton, Algorithms, Part I, Sedgewick and Wayne](https://www.coursera.org/learn/algorithms-part1) · course<br>[italoalmeida0/ft_ps_tester](https://github.com/italoalmeida0/ft_ps_tester) · repo<br>[italoalmeida0/ft_ps_visu](https://github.com/italoalmeida0/ft_ps_visu) · repo<br>[VisuAlgo, Sorting](https://visualgo.net/en/sorting) · course<br>[mcombeau/push_swap/src](https://github.com/mcombeau/push_swap/tree/main/src) · repo<br>[mleitao and ohaponiu, push_swap 1.2, on Codeberg](https://codeberg.org/twennyfour/push_swap) · repo<br>[Dan Sylvain, My implementation of the 42 push_swap project](https://dansylvain.com/blog/algorithm/my-implementation-of-the-42-push-swap-project) · article |

---

← [ms-00-foundations](../ms-00-foundations) · [the roadmap](../README.md) · [ms-02-python-sysadmin](../ms-02-python-sysadmin) →
