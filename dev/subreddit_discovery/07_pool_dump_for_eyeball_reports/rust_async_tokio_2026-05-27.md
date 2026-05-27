# Pool Dump: "rust async tokio" — 2026-05-27

Query: `rust async tokio`
Subs queried: r/rust, r/learnrust, r/rust_gamedev
Pool size: 220 posts (after dedup)
Dedup ratio: 1.00

## Per-Sub Contribution

| Sub | Raw | Contribution |
|---|---|---|
| r/rust | 100 | 100 |
| r/learnrust | 100 | 100 |
| r/rust_gamedev | 20 | 20 |

## Full Pool (sorted by score desc)

### Post 1
**r/rust** · score=922 · comments=382 · upvote_ratio=0.89 · age=50d · [permalink](https://reddit.com/r/rust/comments/1seu7p2/unpopular_opinion_rust_should_have_a_larger/)

**Unpopular opinion: Rust should have a larger standard library**

I don't want to have to pull hundreds of 3rdparty crates that I am not (and nobody) audits for a program.

Yes, you can put mitigations in place, but by the time you detect a malware in a dependency three levels deep, your secrets might already have been exfiltrated!

Look at how Go does their standard library, you can surely build complex programs without depending on many 3rdparty packages.

The argument to keep std lean usually goes about not wanting to make breaking changes and thus not willing to ossify progress/development of a certain module.

I don't want to pick a single crate here but just look at the all time crate downloads and you'll get an idea. It's not as bad as npm leftpad situation, granted.

Again looking at Go for inspiration, one idea could be a \`std::x\` (from Go's golang.org/x) where experimental and allowed+prone to breaking changes can live in, and as their APIs stabilize and mature can be moved into std proper.

I know people usually just crate add whatever and as long as the crate is "blessed" they dont pay much attention, but many fundamental crates still pull in more dependencies that you might not have heard of, are maintained by people who could get compromised without anyone noticing (as opposed to it being maintained by the Rust team).

While we're at it with unpopular opinions, can Rust steal Zig's IO idea so we dont need to divide the ecosystem between Tokio and non-Tokio async crates?

---

### Post 2
**r/rust** · score=837 · comments=184 · upvote_ratio=0.93 · age=388d · [permalink](https://reddit.com/r/rust/comments/1kegysp/im_tired_of_async_web_frameworks_so_i_built/)

**🚫 I’m Tired of Async Web Frameworks, So I Built Feather**

I love Rust, but async web frameworks feel like overkill for most apps. Too much boilerplate, too many `.await`s, too many traits, lifetimes just to return "Hello, world".

So I built [**Feather**](https://crates.io/crates/feather) — a tiny, middleware-first web framework inspired by Express.js:

* ✅ No async — just plain threads(Still Very performant tho)
* ✅ Everything is middleware (even routes)
* ✅ Dead-simple state management
* ✅ Built-in JWT auth
* ✅ Static file serving, JSON parsing, hot reload via CLI

Sane defaults, fast dev experience, and no Tokio required.

If you’ve ever thought *"why does this need to be async?"*, Feather might be for you.

---

### Post 3
**r/rust** · score=392 · comments=120 · upvote_ratio=0.93 · age=205d · [permalink](https://reddit.com/r/rust/comments/1onks5m/i_was_tired_of_50ms_shell_latency_so_i_built_a/)

**I was tired of 50ms+ shell latency, so I built a sub-millisecond prompt in Rust (prmt)**

Hey /r/rust,

Like many of you, I live in my terminal. I was using Starship for a while, and while it's a fantastic project, I couldn't shake the feeling of latency. A 10-50ms delay for every single prompt (and even worse over SSH) felt like a constant papercut.

I wanted a prompt that felt truly instant. My goal was to get rendering down to the sub-millisecond range, and to do it with predictable performance (i.e., no async runtime).

So, I built prmt: an ultra-fast, customizable shell prompt generator written in Rust.

GitHub Repo: https://github.com/3axap4eHko/prmt

Crates.io: https://crates.io/crates/prmt

### Why is it so fast?

This is where Rust shines. The core design philosophy was to do as little as possible and be as efficient as possible.

Zero-Copy Parsing: The prompt format string is parsed with minimal to no allocations.

SIMD Optimizations: String processing is heavily optimized.

No Async Runtime: This is a key feature. prmt doesn't use Tokio or any async runtime. This means no scheduler overhead and, more importantly, predictable latency. Your prompt will never be slow because an async task is being polled.

Single Binary, Zero Dependencies: It's a single, tiny binary. Just cargo install prmt and you're good to go.

### The Benchmarks

This is what I was aiming for. The renderer itself is in the microseconds. The only thing that takes time is checking for things like git status or project versions (rustc --version).

Here's a comparison against the most popular prompts:

| Prompt Tool | Typical Render Time | What's Slow? |
| --- | --- | --- |
| prmt (Typical) | ~1-2 ms | Git status check |
| prmt (Fast mode) | < 5 ms | Skips all version calls |
| prmt (Minimal) | ~10 µs | (Nothing) |
| starship | ~10-50 ms | Async runtime, version detection |
| oh-my-posh | ~20-100 ms | Heavier binary, version detection |

Even in a "full" setup (path, git, rust version, node version), prmt clocks in around 25-30ms, and that's only because it's shelling out to `rustc --version`. If you don't need versions, the --no-version flag keeps it under 5ms.

### Try it yourself

If you're also chasing that "instant" feeling, you can install it easily:
```bash
cargo install prmt
```

Then just add it to your shell's config.

Bash (~/.bashrc):
```bash
PS1='$(prmt --code $? "{path:cyan:s} {git:purple:s:on :} {ok:green}{fail:red} ")'
```

Zsh (~/.zshrc):
```bash
# Add this line first
setopt PROMPT_SUBST

# Add the prompt
PROMPT='$(prmt --code $? "{path:cyan:s} {git:purple:s:on :} {ok:green}{fail:red} ")'
```

Fish
```fish
function fish_prompt
    set -l code $status
    prmt --code $code "{path:cyan:s} {git:purple:s:on :} {ok:green}{fail:red} "
end
```

It's fully customizable, but it works great out of the box. The README has the full format cheatsheet.

I built this to solve my own problem, but I'm hoping others find it useful too. I'd love to get feedback from the Rust community on the code, performance, or any features you think are missing!

---

### Post 4
**r/rust** · score=382 · comments=46 · upvote_ratio=0.95 · age=106d · [permalink](https://reddit.com/r/rust/comments/1r1emah/rewrote_my_nodejs_data_generator_in_rust_20x/)

**Rewrote my Node.js data generator in Rust. 20x faster, but the 15MB binary (vs 500MB node_modules) is the real win.**

Hey everyone,

I've been building Aphelion (a tool to generate synthetic data for Postgres/MySQL) for a while now. The original version was written in TypeScript/Node.js. It worked fine for small datasets, but as schemas grew complex (circular dependencies, thousands of constraints), I started hitting the classic Node memory limits and GC pauses.

So, I decided to bite the bullet and rewrite the core engine in Rust.

**Why I chose Rust:** I kept seeing Rust pop up in Linux kernel news and hearing how tools like `ripgrep` were crushing their C/C++ ancestors. Since Aphelion needs to be a self-contained CLI tool (easy to `curl` onto a staging server or run in a minimal CI container), the idea of a single static binary with no runtime dependencies was the main selling point.

I considered Go, but I really needed the strict type system to handle the complexity of SQL schema introspection without runtime errors exploding in my face later.

**The Results:** I expected a speedup, but I wasn't expecting this much of a difference:

* **Speed:** Went from \~500 rows/sec (Node) to \~10,000+ rows/sec (Rust).
* **Memory:** Node would creep up to 1GB+ RAM. The Rust version stays stable at \~50MB.
* **Distribution:** This is the best part. The Node version was a heavy docker image or a `node_modules` mess. The Rust build is a single \~15MB static binary.

**The Stack / Crates:**

* `sqlx`: For async database interaction.
* `clap`: For the CLI (v4 is amazing).
* `tokio`: The runtime.
* `indicatif`: For the progress bars (essential for CLI UX).
* `fake`: For the actual data generation.
* **Topological Sort**: I ended up implementing Kahn's Algorithm from scratch rather than using a graph crate. It gave me full control over cycle detection and resolving self-referencing foreign keys, which was the bottleneck in the Node version.

**The Hardest Part:** Adapting to Rust's ownership model for database operations. The borrow checker forced me to rethink connection pooling and data lifetimes—which, to be honest, eliminated entire classes of race conditions that existed in the Node.js version but were just silent failures.

Also, while I'm still treating exotic Postgres types (like `ltree` or PostGIS geometry) as strings under the hood, `sqlx`'s compile-time query verification caught so many edge cases in formatting that I never knew existed.

It’s been a learning curve moving from the flexibility of JS objects to the strictness of the borrow checker, but the confidence I have in the generated binary is worth it.

If you're curious about the tool or the implementation, the project is here:[Algomimic](https://algomimic.com/)

Happy to answer questions about the rewrite or the specific `sqlx` pain points I hit along the way!

---

### Post 5
**r/rust** · score=369 · comments=139 · upvote_ratio=0.82 · age=7d · [permalink](https://reddit.com/r/rust/comments/1tipknk/rmux_native_terminal_multiplexer_in_rust/)

**RMUX: native terminal multiplexer in Rust (Linux/macOS/Windows) with a programmable SDK**

I've spent the last few months building RMUX, a terminal multiplexer written from scratch in Rust.

**What it is**

A tmux-compatible multiplexer with about 90 command snapshots covered in the docs, plus a second surface: a typed async Rust SDK talking to the same local daemon. Many tmux-style workflows, keybindings, and scripts should feel familiar, but RMUX also exposes structured automation primitives instead of only terminal text scraping.

**Architecture**

* One local daemon and one wire protocol behind the public surfaces: a tmux-style CLI, a typed SDK, and a ratatui integration crate.
* Native PTY/runtime handling per platform: Unix PTYs + Unix domain sockets on Linux/macOS, real ConPTY + Named Pipes on Windows. No WSL required. Getting ConPTY to behave was one of the hardest parts. And Tokio for async ofc
* The SDK exposes typed handles for \`Session\` / \`Window\` / \`Pane\`, with stable pane IDs, structured snapshots, output streams, and locator-style waits.

**Example:**

    pane.get_by_text("Ready").wait_for().await?;
    pane.keyboard().type_text("hello").await?;
    pane.wait_for_load_state(TerminalLoadState::Quiet).await?;
    pane.expect_visible_text().to_contain("hello").await?;

The public SDK/protocol/render crates use \`#!\[forbid(unsafe\_code)\]\`; unsafe code is isolated in the low-level platform crates that need OS/PTY/IPC FFI.

**Why I built it**

I've been using tmux for a long time and grew tired of having to do grep every now and since. I then thought that adding playwright capabilities and rewriting everything in Rust would be a game changer. I hope you will like it :) You can do so much: ci, agents orchestration, testing TUIs, building custom dashboards... and it includes natively ratatui.

Repo: [https://github.com/Helvesec/rmux](https://github.com/Helvesec/rmux)

Docs + demos: [https://rmux.io](https://rmux.io)

Install: `cargo install rmux --locked`

 It's a v0.2 preview. Very open to feedback on the architecture, the async API design, or how I'm handling ConPTY. Happy to answer anything.

---

### Post 6
**r/rust** · score=362 · comments=17 · upvote_ratio=0.99 · age=1730d · [permalink](https://reddit.com/r/rust/comments/pfhj56/crust_of_rust_asyncawait_video/)

**Crust of Rust: async/await [video]**

(no body — link/image post)

---

### Post 7
**r/rust** · score=358 · comments=32 · upvote_ratio=0.99 · age=1848d · [permalink](https://reddit.com/r/rust/comments/n5qs83/tokioconsole_a_new_debugging_tool_for_async_rust/)

**tokio-console: a new debugging tool for async Rust**

(no body — link/image post)

---

### Post 8
**r/rust** · score=346 · comments=29 · upvote_ratio=0.99 · age=2495d · [permalink](https://reddit.com/r/rust/comments/ciy9o3/psa_tokio_hyper_and_hypertls_all_support/)

**PSA: Tokio, Hyper and Hyper-tls all support async/await and std::future on master now!**

I was excited to notice that the core libraries I use (most notably tokio, hyper, hyper-tls) for a little Rust project of mine ([https://github.com/jsdw/weave](https://github.com/jsdw/weave)) now support \`std::future\` and async/await on their master branches. 

As a result, I've been able to throw away all of the futures 0.1 and compatibility layer stuff and migrate fully to the new Futures! At present, this means pointing to github branches rather than cargo packages, but I've not run into any issues doing so, and it's been exciting getting to see what the future holds (pun intended)! 

What libraries are you guys waiting on to support the new std::futures stuff?

---

### Post 9
**r/rust** · score=338 · comments=201 · upvote_ratio=0.80 · age=756d · [permalink](https://reddit.com/r/rust/comments/1chlsi6/rust_is_great_as_long_as_you_dont_have_to_async/)

**Rust is great as long as you don't have to async**

I really love working on Rust up until I have to add async to the mix. Lately I just avoid adding async at all costs because it just comes with so many caveats and gotchas that the effort is sometimes not worth the performance improvement.  Some of the things that I absolutely find annoying:

- async is not part of rust, it's a library. The main one being Tokio with no real alternative. I applaud the work done on this but it all just feels horribly hacky. 

- any time you have to use async you taint all your functions and types with it. As if dropping a bucket of paint (worse than paint but let's keep it civil) all over your code. It makes refactoring a horrible experience. As you crawl your codebase to make it async you eventually end up with an impossible task and have to find ugly alternatives (looking at you async fn in traits)

- while the rust compiler has been an amazing tool along the journey, it just fails miserably with async. It won't complain at all if you forgot to remove a blocking fs call in an async context and of course it will fail horribly at run time. And when the program eventually crashes, it will just render the most obscure stacktrace i've ever seen. FAR from the developper experience of vanilla Rust.

Overall for such a great language with so many features, it just feels broken as soon as you put your finger in the async business.  I ve been looking at the async improvement proposals but apart from async fn traits, i just don't see anything revolutionary that would make the experience better. 

At some point, shouldn't it just be part of the language if async Rust is to improve in a major way ? 

Disclaimer: I am not a Rust expert, but i ve been programming for 25+ years in many different languages.

---

### Post 10
**r/rust** · score=336 · comments=78 · upvote_ratio=0.93 · age=348d · [permalink](https://reddit.com/r/rust/comments/1lagmig/hot_take_tokio_and_asyncawait_are_great/)

**Hot take: Tokio and async-await are great.**

Seeing once again lists and sentiment that threads are good enough, don't overcomplicate. I'm thinking exactly the opposite. Sick of seeing spaghetti code with a ton of hand-rolled synchronization primitives, and various do\_work() functions which actually blocks potentially forever and maintains a stateful threadpool.

async very well indicates to me what the function does under the hood, that it'll need to be retried, and that I can set the concurrency extremely high.

Rust shines because, although we spend initially a lot of time writing types, in the end the business logic is simple. We express invariants in types. Async is just another invariant. It's not early optimization, it's simply spending time on properly describing the problem space.

Tokio is also 9/10; now that it has ostensibly won the executor wars, wish people would be less fearful in depending directly on it. If you want to be executor agnostic, realize that the usecase is relatively limited. We'll probably see some change in this space around io-uring, but I'm thinking Tokio will also become the dominant runtime here.

---

### Post 11
**r/rust** · score=320 · comments=16 · upvote_ratio=1.00 · age=2484d · [permalink](https://reddit.com/r/rust/comments/cnrzb6/ann_tokio_v020alpha1_now_with_async_await/)

**[ANN] Tokio v0.2.0-alpha.1; now with async & await.**

(no body — link/image post)

---

### Post 12
**r/rust** · score=297 · comments=15 · upvote_ratio=0.97 · age=207d · [permalink](https://reddit.com/r/rust/comments/1olokba/async_rust_explained_without_tokio_or_smol/)

**Async Rust explained without Tokio or Smol**

I'm actually really proud of this one (minor mistakes aside, see the pinned comment). If you've ever wondered what's going on when you use async Rust, or what gotchas to watch out for and why, this is the guide for you.

We go through Pin, Futures, Executors, Wakers  async/awake, Join and common gotchas in under 30mins.

---

### Post 13
**r/rust** · score=280 · comments=46 · upvote_ratio=0.90 · age=1d · [permalink](https://reddit.com/r/rust/comments/1tou27c/13k_lines_of_rust_later_from_toy_compiler_to/)

**13K Lines of Rust Later: From Toy Compiler to Production Runtime in 90 Days**

Hi! Software is never really done, but my compiler finally feels "finished," so I wanted to share it.

Its Edge Python, a sandboxed Python subset that compiles to one around 170KB WASM module and runs anywhere WASM does (browser, Cloudflare Workers, Wasmtime). 13,000 lines of `no_std` Rust. I always loved Python syntax and wanted to run it everywhere, safely, for the web.

Where in these 90 days the project got a sponsor, who is interested in running more than 7k lines of Python on the client side to save computation and reduce latency (zero codebase changes, just a packages.json file).

Here's a little bit about this compiler:

In CPython, await only works inside async def, so asyncness infects the whole call chain. I moved te scheduler into the VM instead. Coroutines are heap objects with fully snapshotted state, so a suspension point (sleep, receive, fetch) can fire from any function, even a plain def or module top level (all of this based on the wonderfull tokio package).

The VM snapshots the live frame, parks it on the enclosing coroutine, and walks frames inside-out on resume. try/except survives it.

    def setup(label):
        sleep(0) # suspends inside an ordinary def, no async/await
        return f"ready:{label}"
    print(setup("x")) # works at module top-level too

Structured concurrency (gather, with\_timeout, run, cancel) ships as builtins, and the VM never reimplements an event loop: it parks a coro as WaitingHostCall(id) and lets the hosts loop (a browser Promise, Wasmtime) signal readiness.

With no host time hook,`sleep()` runs on a deterministic virtual clock, so concurrent code is instant and reproducible under test.

One more for this crowd: the bytecode is SSA-versioned with Phi at control-flow joins, which you rarely see in a stack VM this small. A hand-written Pratt parser emits it directly, no AST in between.

Demo: [demo.edgepython.com](https://demo.edgepython.com/)  
Docs: [edgepython.com](https://edgepython.com/getting-started/quickstart)  
GitHub: [github.com/dylan-sutton-chavez/edge-python](https://github.com/dylan-sutton-chavez/edge-python/)

Happy to go deep on the suspension mechanism or the inline caches. Feedback welcome.

---

### Post 14
**r/rust** · score=262 · comments=306 · upvote_ratio=0.84 · age=278d · [permalink](https://reddit.com/r/rust/comments/1mx8izf/does_rust_complexity_ever_bother_you/)

**Does Rust complexity ever bother you?**

I'm a Go developer and I've always had a curiosity about Rust. I've tried to play around and start some personal project in it a few times. And it's mostly been ok. Like I tried to use [hyper.rs](http://hyper.rs) a few times, but the boilerplate takes a lot to understand in many of the examples. I've tried to use tokio, but the library is massive, and it gets difficult to understand which modules to important and now important. On top of that it drastically change the async functons

I'm saying all that to say Rust is very complicated. And while I do think there is a fantastic langauge under all that complexity, it prohibitively complex. I do get it that memory safety in domains like RTOS systems or in government spaces is crucial.  But it feels like Rust thought leaders are trying to get the language adopted in other domains. Which I think is a bit of an issue because you're not competing with other languages where its much easier to be productive in.

Here is my main gripe with the adoption. Lots of influencers in the Rust space just seem to overlook its complexity as if its no big deal. Or you have others who embrace it because Rust "has to be complex".  But I feel in the enterprise (where adoption matters most), no engineering manager is really going to adopt a language this complex.

Now I understand languages like C# and Java can be complex as well.  But Java at one time was looked at as a far simpler version of C++, and was an "Easy language". It would grow in complexity as the language grew and the same with C#. And then there is also tooling to kind of easy you into the more complex parts of these languages.

I would love to see Rust adopted more, I would. But I feel advociates aren't leaning into its domain where its an open and shut case for (mission critical systems requiring strict safety standards).  And is instead also trying to compete in spaces where Go, Javascript, Java already have a strong foothold.

Again this is not to critcize Rust. I like the language. But I feel too many people in the Rust community talk around its complexity.

---

### Post 15
**r/rust** · score=249 · comments=23 · upvote_ratio=0.98 · age=1623d · [permalink](https://reddit.com/r/rust/comments/ri70lk/my_heart_is_making_a_small_jump_long_awaited/)

**My heart is making a small jump: Long awaited *cough* tokio-rs/console: a debugger for async rust just released initially!**

(no body — link/image post)

---

### Post 16
**r/rust** · score=233 · comments=19 · upvote_ratio=0.97 · age=1390d · [permalink](https://reddit.com/r/rust/comments/whj1zr/fang_async_background_processing_for_rust/)

**Fang, async background processing for Rust**

(no body — link/image post)

---

### Post 17
**r/rust** · score=223 · comments=33 · upvote_ratio=0.99 · age=2324d · [permalink](https://reddit.com/r/rust/comments/ep0mgf/announcing_v02_of_sqlx_the_async_pure_safe_rust/)

**Announcing v0.2 of SQLx (the async, pure, safe Rust SQL crate featuring compile-time checked queries without a DSL), now with support for Tokio, TLS, and transactions**

(no body — link/image post)

---

### Post 18
**r/rust** · score=210 · comments=22 · upvote_ratio=0.97 · age=343d · [permalink](https://reddit.com/r/rust/comments/1lf0bof/rewriting_kafka_in_rust_async_insights_and/)

**Rewriting Kafka in Rust Async: Insights and Lessons Learned in Rust**

Hello everyone, I have taken some time to compile the insights and lessons I gathered during the process of rewriting Kafka in Rust([https://github.com/jonefeewang/stonemq](https://github.com/jonefeewang/stonemq)). I hope you find them valuable.

The detailed content can be found on my blog at: [https://wangjunfei.com/2025/06/18/Rewriting-Kafka-in-Rust-Async-Insights-and-Lessons-Learned/](https://wangjunfei.com/2025/06/18/Rewriting-Kafka-in-Rust-Async-Insights-and-Lessons-Learned/)

Below is a concise TL;DR summary.

1. Rewriting Kafka in Rust not only leverages Rust’s language advantages but also allows redesigning for superior performance and efficiency.
2. Design Experience: Avoid Turning Functions into async Whenever Possible
3. Design Experience: Minimize the Number of Tokio Tasks
4. Design Experience: Judicious Use of Unsafe Code for Performance-Critical Paths
5. Design Experience: Separating Mutable and Immutable Data to Optimize Lock Granularity
6. Design Experience: Separate Asynchronous and Synchronous Data Operations to Optimize Lock Usage
7. Design Experience: Employ Static Dispatch in Performance-Critical Paths Whenever Possible



---

### Post 19
**r/rust** · score=182 · comments=49 · upvote_ratio=0.97 · age=2119d · [permalink](https://reddit.com/r/rust/comments/i5hppj/smol_vs_tokio_vs_asyncstd/)

**smol vs tokio vs async-std;**

Hello!

I'm trying to understand the motivation behind `smol` (and related crates) a little better, as compared with `tokio` and `async-std`. More generally, I want to make sure that have a good enough understanding of the current world of async!

Here's my current understanding in the form of numbered points (to hopefully make them easier to reply to!):

1. Futures need to be polled to completion. This is the job of an _executor_. Some futures additionally need to wait for events from the kernel to know when there might be data ready to read from a file, or somesuch. A _reactor_ handles this (by using `mio`, or `polling` for instance to register for events from the kernel and know when things might be able to progress).

2. `tokio` has an executor and reactor bundled within it. Futures that rely on the `tokio::io/fs` need to be run inside the context of a tokio runtime (which makes the tokio reactor available to them and allows spawning), and so you must remember to start one up before using tokio related bits. These futures can be run on any executor, though, I think.

3. `async-std` and `smol` both use the same underlying executor and reactor code now.

4. `smol` is really just a light wrapper around `async-executor`, and doesn't come with a reactor itself. Crates like `async-io` (which `async-net` builds on) start up a reactor on-demand when it's needed by certain futures (for async io and timers). Futures that rely on these underlying crates like `async-net` for instance, don't care about the executor that runs them or about any reactor existing or being in scope (it'll start as needed).

5. Spawning futures: `tokio`, `async-std` and `smol` all start up an executor (or multiple of them), and if you try to spawn a future, you'll need to spawn it into one of these executors (ie, there is no generic way to spawn a future onto "whatever is available").

6. `smol` and `async-std` can be asked to start up a tokio runtime so that tokio related futures will run and can be spawned without issue. Tokio bits will then run inside a separate tokio runtime that lives alongside the bits `smol` spins up.

7. If I want to write a library that's generic over whether it's run by `tokio`, `async-std` etc, and don't want to use feature flags to conditionally code for each one, then I need to: 
  a. avoid spawning futures in my library (which then ties me to a given executor)
  b. either make users kick off a `tokio` runtime, or base the library on something like `async-io`/`async-net` which will spin up a runtime behind the scenes as necessary, or write my own runtime and spin that up as needed.

8. If I want to write application code that doesn't care whether the future it runs relies on `tokio` or `async-std` features, using `smol` or `async-std` at the top level are probably the easiest way to do this; either will spin up a `tokio` runtime as needed, and`smol`+`async-std` are compatible with each other and rely on the same fundamentals now.

9. `smol` takes a slightly different direction than `tokio` by splitting up the async primitives that you may need (eg executor and reactor) into separate crates and expecting that users should pick and mix between these different crates as needed. The observable impact of this for me is that futures written in this way don't depend on (for instance) a global reactor, or a global thread-pool for blocking operations, and instead will spin them up as needed (rather than the `tokio` approach of expecting these things to exist when the future runs). I feel like there's something fundamental I might be missing here though?

10. When `smol` makes the claim that "All async libraries work with smol out of the box." in its README, it is specifically referring to `tokio` and `async-std` based libraries. Is there a more fundamental claim though that's being made here though? I can see that `smol` encourages futures to pull in and spin up things like reactors as needed, which in turn makes them more portable, but is there more to it?

I'm hoping that I've generally got the gist here; I guess I have a few questions over `smol` and its philosophy, and am interested to know if it is doing something fundamnetally different which could help bridge the gap between different async ecosystems (eg tokio and async-std). I'm also interested in making sure that I use the right building blocks if I create my own async libraries.

Thanks for reading; I'm looking forward to being corrected :)

---

### Post 20
**r/rust** · score=180 · comments=55 · upvote_ratio=0.98 · age=3584d · [permalink](https://reddit.com/r/rust/comments/4vzomj/announcing_tokio_a_finagle_inspired_network/)

**Announcing Tokio: A Finagle inspired network application framework for Rust.**

(no body — link/image post)

---

### Post 21
**r/rust** · score=151 · comments=27 · upvote_ratio=0.98 · age=2327d · [permalink](https://reddit.com/r/rust/comments/enphc2/an_update_on_rust_database_connectivity_rdbc_and/)

**An update on Rust Database Connectivity (RDBC) and news about the move to Tokio**

(no body — link/image post)

---

### Post 22
**r/rust** · score=147 · comments=61 · upvote_ratio=0.90 · age=983d · [permalink](https://reddit.com/r/rust/comments/16kzqpi/why_is_async_code_in_rust_considered_especially/)

**Why is async code in Rust considered especially hard compared to Go or just threads?**

I've read recently that using async Rust is much harder than Go (gorountines) or just threads. I wonder why?

As an example, let's say we need to run some cpu heavy operation (let's say 3 seconds blocking a thread) within a web service. 

1. Async Rust with Tokio just blocking the task

2. Async Rust with Tokio using spawn_blocking

3. Go just blocking the goroutine

4. Go scheduling the cpu heavy work on a new goroutine

I don't see why blocking in Rust (1.) is more harmful than blocking in Go (3.). 

And why spawning a new thread in Rust (2.) is more difficult or more dangerous (if at all) than spawning a new goroutine (4.)?

---

### Post 23
**r/rust** · score=141 · comments=30 · upvote_ratio=0.97 · age=3044d · [permalink](https://reddit.com/r/rust/comments/7syxw4/rust_2018_core_embeddedsimd_intermesiate/)

**Rust 2018: Core, Embedded+SIMD, Intermesiate documenation, Async**

Hi there! I'm Nico, and I've been lurking around these parts for about a year now. I thought I'd give my 2 cents on Rust's 2018 plans. Note: this post will be a bit shorter than normal, and hosted here on Reddit, as I'm away travelling currently, and only have access to my phone.

My Backgound: JavaScript (and php/python and a few others. I spent 3 months earlier this year writing an ETL pipeline in Rust after it became clear that a node.js version was just going to be too slow.

My suggestions for priorities are as follows (in order):

# 1. Core Language Features

**1.1 Non-Lexical Lifetimes** - this is a pedagogical issue, but it's not only a pedagogical issue. My ETL pipeline had a parser iterator which worked beautifully with a few nested match statements: the logic was somewhat complex, but it was highly readable. Unfortunately this version didnt compile due to lack of NLL, and the workaround made the code degenerate into a functional, but unmaintainable mess. Let's get this one stable!

**1.2. Impl Trait** - lots of important use cases (like returning unboxed closures/futures) just aren't possible without this feature. It's nearly done. Enough said.

**1.3 ? in main** - A quick win, and greatly simplifies the learning story around error handling.

**1.4 Proc Macro** - A large part of the ecosystem is starting to depend on this, and IMO some parts of it that are currently sufficing with 'macro-by-example' ought to switch to these: proc macros allow better error messages, which are one of the best things about Rust. Also, many language experiments are first implemented as macros. Having these available on stable Rust would be a big win.

**1.5 Const Generics** - Working with arrays is a key part of Rust's performance story, and currently this is basically somewhat broken. I consider this important because some of the libraries that need it most (e.g. linear algebra ones) are really foundational, and are the sorts of libs that get whole ecosystems built around them. And also because these libs will basically need a complete redesign of their APIs when this feature lands. Best to bite the bullet and get this out of the way sooner rather than later.

**1.6 Specialization and GATs can wait...** - I'd love to see these features. I think they're really important, I'd like to see ongoing foundational work towards them, and they would probably be top of my 2019 list. However, my understanding is that these are a lot of work, and I believe we can live without them being stablised this year.

# 2 Embedded / Systemsy Things

I'm not an embedded developer (yet!), but this seems like a use case where, with a little work, Rust becomes very attractive for production use cases. A bonus here is thatmany of the features required for embedded Rust also bring big benefits to 'ordinary' Rust code.

**2.1 Xargo integrated with Cargo** - Cross compilation is a neccesity for embedded development, but it is also really convenient for fully fledged systems. One use case I would find particularly useful is being able to cross compile from my Mac dev laptop to a linux deployment target. Golang does this seamlessly. It would be awesome if we could too. Note that this is an unexpected speed bump for people coming from interpreted languages which (mostly) work cross platform from a single deploy artifact.

**2.2 Inline ASM** - Again, an absolute necessity for embedded development, but this would also benefit libraries such as `ring` which currently rely on asm-via-c. This could also help reduce cross compilation headaches as it reduces reliance on c compilers.

**2.3 Stable custom allocator api** - Again necessary for embedded. Also could help with the very common complaint that Rust binaries are too big / use too much memory, both of which can often be blamed on Jemalloc.

**2.4 SIMD** - Not really embedded related, bit similar in that it is exposing raw system functionality. Rust claims performance parity with C/C++, but until we have explicit SIMD that's not quite true for a number of use cases. This isn't a feature I am personally likely to use, but I look forward libraries that I'm using 'magically' being faster.

# 3 Intermediate Documentation

This has been mentioned elsewhere, but I'd like to try and explain a little about what I mean by this.

For me, coming from JavaScript, Rust's type system, and the ways of modelling data it provides you are absolutely fantastic, and much more natural than Java style classes. For a few reasons:

**3.1 Traits are basically duck typing + type safety, and they all-but-solve multiple inheritance issues.** The JavaScript way of thinking where I don't care what type my value is as long as it implements the right methods translates almost completely into Rust (bonus: I don't need runtime type gaurds).

In a class based language you probably have a domain object, which you tranform into some other kind if object to do things like insert into a database. In Rust you add `#[derive (Queryable)]` to your struct, and it just works. Ditto with Serde. That is awesome, let's shout about it!

**3.2 Enums mean reliable code** - coming from JavaScript which doesn't even have basic enums, these were a bit of a revelation to me. They make writing some kinds of code easier and more natural than is possible on other langauges, but the best bit was that my enum based Rust code has been incredibly reliable. I think my code had 5 major bugs (once it compiled). 4 were incorrect business logic an an if statment (the same one!), and 1 was in the first file I write where I had sloppily left things stringly typed. This is a huge selling point for Rust, but isn't obvious to people who haven't used it.

**3.3 Lightweight types (e.g. newtypes)** - in most languages I feel like the typesystem is getting in my way. Why does the compiler care exactly what type I'm using? (I know why, but it's still annoying!) Newtypes that are zero-cost are wonderful because they allow me to statically express the constraints that *I* care about. This is really intuitive, and again contributes to program reliability.

**What I would really like to see is a walkthrough of creating a medium-sized program in Rust, which starts with a well-specified (in english) problem description, considers how you might solve in a traditional Java/python/C++ language (I think could be managed all in one walkthrough), _shows the closest transliteration into Rust_, and then shows what an idiomatic solution looks like.**

**If this could cover issues such as Classes -> Traits+Enums, and how to grt around ownership issues in the real world (preferably showing both 'clone all the things' and 'lifetime annotation' options), I think this could make Rust a lot more approachable.**

# 4 Async

Rust's USP on the server is very simple:

More performant/memory efficient, more reliable, and code that looks not unlike JavaScript/Python (and arguably we can actually do better than these langs in cases where type checks are needed.

A lot of these services are going to want to use Async IO. My thoughts on this for 2018 are:

**4.1 Tokio needs a lot of work** - I come from a JavaScript background. I have a decent mental model of how Async IO works. I do not understand tokio, and the code seems horrible compared to promise based JS (I think this may have to do with explicit typing of errors). I think the new focus on tokio-core seems like a good direction.

**4.2 Tokio needs a lot of documentation** - Async is inherently more complex than sync. Notably in that it requires some kind of executor which is non-trivial 3rd party code. I want to know exactly whats going on in this code that is running my code.

**4.3 The lack of multithreaded tokio cores concerns me** - Node.js is pretty quick for IO bound workloads. But it maxes out at one core, and scaling it further is a royal pain. It seems like Rust ought to be in a position to say triple performance by using 4 cores (note: not quadruple). This is particularly relevant on servers with 10s of cores (they're only going to get more). Perhaps I don't properly understand the performance implications, but my impression is that 'we could do that, but maybe 1 core is good enough (and we already have that implemented)'. Personally I would like to see experimentation around a multicore version this year, before tokio is stablised.

**4.4 Async/Await sugar can wait...** - until 2019 to be stablised. My experience with JavaScript is that in order to use async/await properly you really want to understand the underlying promises. I anticipate the same being true here, so I would prefer work to go into makig tokio realy solid and approachable than rushing async/await sugar. Of course, if theres extra time then I won't be complaining!

----

I guess this didn't turn out that short! Finally as a bonus point on tooling: as a JS developer I don't expect much in terms of fancy refactoring or anything. However, if we could the basics (autocomplete, compiler errors inline editor, docs on hover over type) *reliable and fast*, that would make a big difference.

---

### Post 24
**r/rust** · score=115 · comments=135 · upvote_ratio=0.90 · age=3331d · [permalink](https://reddit.com/r/rust/comments/657wfa/moving_to_tcpstream_bye_tokio_adventures_in_rust/)

**Moving to TCPStream, Bye Tokio! – Adventures in Rust**

(no body — link/image post)

---

### Post 25
**r/rust** · score=111 · comments=119 · upvote_ratio=0.80 · age=214d · [permalink](https://reddit.com/r/rust/comments/1ofwjuw/whats_the_usecase_for_tokio_and_async/)

**What's the use-case for tokio and async ?**

I know that tokio is a very (the most?) popular async runtime for Rust.

But why do I see it in places like this: [https://github.com/aya-rs/aya-template/blob/main/%7B%7Bproject-name%7D%7D/src/main.rs#L73](https://github.com/aya-rs/aya-template/blob/main/%7B%7Bproject-name%7D%7D/src/main.rs#L73) ? Tokio is a large dependency, right? Why's it added to the sample?

AFAIK, async's use-case is quite niche. It's needed when (a) you have a lot of tasks too small to spawn threads (b) the tasks have slow operations and (c) writing a custom workload scheduler is too hard.

What's async and tokio are for? What am I missing?

---

### Post 26
**r/rust** · score=105 · comments=15 · upvote_ratio=0.98 · age=2096d · [permalink](https://reddit.com/r/rust/comments/ijh0mw/oxidizer_a_rust_async_orm_based_on_tokiopostgres/)

**Oxidizer: A rust async orm based on tokio-postgres and refinery**

Hi folks! I've been working with a couple of friends (vandre and davysson) on a Rust orm based on tokio-postgres and refinery.

It's fully async (thanks to tokio-postgres) and has one handy macro to generate the necessary code. It supports relations (many-to-one, many-to-many and one-to-one) and has an experimental migrations support (thanks to refinery).

Please refer to the docs [https://oxidizer.rs/](https://oxidizer.rs/)  and the repo [https://github.com/oxidizer-rs/oxidizer](https://github.com/oxidizer-rs/oxidizer)

This is our first "big" Rust project and I would love to hear feedback from you guys. Where we should improve and which new features it would be nice to include in the future.

---

### Post 27
**r/rust_gamedev** · score=104 · comments=4 · upvote_ratio=0.95 · age=241d · [permalink](https://reddit.com/r/rust_gamedev/comments/1nsp6j3/i_built_a_godotstyle_nodescene_system_in_rust/)

**I built a Godot-style Node/Scene system in Rust. Here's a look at the API and how it differs from ECS**

Hey everyone!



I've always loved the intuitive, object-oriented feel of Godot's scene tree. As a personal project, I decided to see if I could replicate that core logic in idiomatic Rust, focusing on safety, performance, and ergonomics.



The result is a single-threaded scene management library built on a foundation of \`Rc<RefCell<Node>>\`, \`Box<dyn Component>\`, and a simple but powerful signal system.



You create nodes, add components (which are just structs implementing a \\\`Component\\\` trait), and build the tree.



`// Create the scene tree`

`let mut tree = SceneTree::new();`

`// Create a "player" node`

`let player = Node::new("player");`

`// Add components to it`

`player.add_component(Box::new(Transform::new(10.0, 10.0)), &tree)?;`

`player.add_component(Box::new(Sprite::new(texture, params)), &tree)?;`

`player.add\_component(Box::new(PlayerController::new(100.0)), &tree)?;`

`// Add the node to the scene`

`tree.add_child(&player)?;`

2. Logic lives in Components:

Components can modify their own node or interact with the tree during the \\\`update\\\` phase.

`// A simple component that makes a node spin`

`#[derive(Clone)]`

`pub struct Spinner { pub speed: f32 }`

`impl Component for Spinner {`

`fn update(&mut self, node: &NodePtr, delta_time: f64, _tree: &SceneTree) -> NodeResult<()> {`

`// Mutate another component on the same node`

`node.mutate_component(|transform: &mut Transform| {`

`transform.rotation += self.speed * delta_time as f32;`

`})?;`

`Ok(())`

`}`

`// ... boilerplate ...`

`}`



The most critical part is efficiently accessing components in the main game loop (e.g., for rendering). Instead of just getting a list of nodes, you can use a query that directly provides references to the components you need, avoiding extra lookups.

`// In the main loop, for rendering all entities with a Sprite and a Transform`

`tree.for_each_with_components_2::<Sprite, Transform, _>(|_node, sprite, transform| {`

`// No extra lookups or unwraps needed here!`

`// The system guarantees that both \`sprite\` and \`transform\` exist.`

`draw_texture_ex(`

`&sprite.texture,`

`transform.x,`

`transform.y,`

`WHITE,`

`sprite.params,`

`);`

`});`

It's been a fantastic learning experience, and the performance for single-threaded workloads is surprisingly great. I'd love to hear your thoughts





---

### Post 28
**r/rust** · score=103 · comments=9 · upvote_ratio=0.83 · age=89d · [permalink](https://reddit.com/r/rust/comments/1rgcwsn/the_evolution_of_async_rust_from_tokio_to/)

**The Evolution of Async Rust: From Tokio to High-Level Applications**

(no body — link/image post)

---

### Post 29
**r/rust** · score=102 · comments=30 · upvote_ratio=0.98 · age=2284d · [permalink](https://reddit.com/r/rust/comments/f8s43z/new_version_of_thrussh_ssh_clientserver_library/)

**New version of Thrussh (SSH client+server library in pure Rust) now compatible with async/await and Tokio 0.2**

(no body — link/image post)

---

### Post 30
**r/rust** · score=101 · comments=27 · upvote_ratio=0.95 · age=282d · [permalink](https://reddit.com/r/rust/comments/1mtf9c5/introducing_theta_an_async_actor_framework_for/)

**Introducing Theta, an async actor framework for Rust**

[https://github.com/cwahn/theta](https://github.com/cwahn/theta)

Hey r/rust! 👋

I'm excited to share \*\*Theta\*\* - a new async actor framework I've been working on that aims to be ergonomic, minimal, and performant.

There are great actor frameworks out there, but I find some points to make them better especially regarding simplicity and remote support. Here are some of the key features.

* **Async**
   * An actor instance is a very thin wrapper around a `tokio::task` and two MPSC channels.
   * `ActorRef` is just a MPSC sender.
* **Built-in remote**
   * Distributed actor system powered by P2P protocol, `iroh`.
   * Even `ActorRef` could be passed around network boundary as regular data in message.
   * Available with feature `remote`.
* **Built-in monitoring**
   * "Monitor" suggested by Carl Hewitt's Actor Model is implemented as (possibly remote) monitoring feature.
   * Available with feature `monitor`.
* **Built-in persistence**
   * Seamless respawn of actor from snapshot on file system, AWS S3 etc.
   * Available with feature `persistence`.
* **WASM support (WIP)**
   * Compile to WebAssembly for running in browser or other WASM environments

Just published **v0.1.0-alpha.1** on crates.io!  
Would love to hear your thoughts! What features would you want to see in an actor framework?

**Links:**

* 📦 [Crates.io](https://crates.io/crates/theta)
* 🐙 [GitHub](https://github.com/cwahn/theta)
   * [Examples here!!](https://github.com/cwahn/theta/tree/main/theta/examples)
* 📚 [Docs](https://docs.rs/theta)

---

### Post 31
**r/rust** · score=97 · comments=43 · upvote_ratio=0.92 · age=785d · [permalink](https://reddit.com/r/rust/comments/1btrw38/kameo_an_async_actor_library_built_on_tokio/)

**Kameo - an Async Actor library built on Tokio**

I've built an actor library on top of tokio (along with the other dozens that exist in the Rust ecosystem). But I wanted to share to get feedback and in case it may be of any use to anyone.

Kameo came about after iterating on a previous project with heavy use of macros, and I thought it can be done much cleaner without any macros.

[https://github.com/tqwewe/kameo](https://github.com/tqwewe/kameo)

[https://docs.rs/kameo](https://docs.rs/kameo)

The readme has a great overview of the library, but it's essentially a wrapper for spawning tokio tasks, and communicating with them via messages and signals over a mpsc channel.

As per the readme, some key features include:

* **Async**: Built on tokio, actors run asyncronously in their own isolated spawned tasks.
* **Supervision**: Link actors, creating dependencies through child/parent/sibbling relationships.
* **MPSC Unbounded Channels**: Uses mpsc channels for messaging between actors.
* **Concurrent Queries**: Support concurrent processing of queries when mutable state isn't necessary.
* **Panic Safe**: Catches panics internally, allowing actors to be restarted.

It does come with a helper [`#[actor]` macro](https://docs.rs/kameo/latest/kameo/#defining-an-actor-with-macros) for use on impl blocks to generate message structs and implement them from a simple method on your actor.

Here's an example of defining an actor, messages, and spawning it.

    // Define the actor state
    struct Counter {
        count: i64,
    }
    
    impl Actor for Counter {}
    
    // Define messages
    struct Inc { amount: u32 }
    
    impl Message<Counter> for Inc {
        type Reply = i64;
    
        async fn handle(self, state: &mut Counter) -> Self::Reply {
            state.count += self.0 as i64;
            state.count
        }
    }
    
    // Spawn the actor
    let counter_ref: ActorRef<Counter> = Counter { count: 0 }.spawn();
    
    // Send a message to it, receiving the reply
    let count = counter_ref.send(Inc(42)).await?;
    println!("Count is {count}");

**How is Kameo different from other libraries?**

In contrast with Actix, I've always struggled to comfortably use actix, especially when it comes to running async code. Kameo's message handlers are always async, so no special apis are needed for async stuff. There's also a very unscientific benchmark done comparing Actix with Kameo on the readme, it came out to be 13x faster than Actix for sending a simple message.

I've used some other libs over time, and most of them provide some kind of context along with message handlers. Kameo uses `tokio::task_local` internally to set the actors ref, so you can send messages to itself with `self.actor_ref().send_async(...)?`.

Kameo also offers actor linking (inspired by erlang), where actors can be notified of eachother when one dies. Features like this have default behaviour impemented in the [`Actor`](https://docs.rs/kameo/latest/kameo/trait.Actor.html#method.on_link_died) trait, but can be overwritten per actor.

Finally, Kameo has a concept of ["queries"](https://docs.rs/kameo/latest/kameo/trait.Query.html), which are messages that only have read-only access to the actors state. This means multiple queries can be processed concurrently.

---

### Post 32
**r/rust** · score=97 · comments=64 · upvote_ratio=0.94 · age=1175d · [permalink](https://reddit.com/r/rust/comments/11mk07f/is_async_runtime_tokio_overhead_significant_for_a/)

**Is async runtime (Tokio) overhead significant for a "real-time" video stream server?**

I've been looking at open source video conferencing software options, specifically [Jitsi](https://github.com/jitsi/jitsi-videobridge). When reading their [deployment docs](https://jitsi.github.io/handbook/docs/devops-guide/devops-guide-requirements) the phrase "real time" comes up occasionally, for example:

>Jitsi Meet is a ***real-time*** system. Requirements are very different from a web server and depend on many factors. Miscalculations can very easily destroy basic functionality rather than cause slow performance. Avoid adding other functions to your Jitsi Meet setup as it can harm performance and complicate optimizations.

I haven't worked with video streams or video codecs before, but I imagine the real time performance requirements of streaming video are quite different in terms of rigor from those of RTOS's where there's a degree of deterministic scheduling and minimal interrupt latency.

I want to learn about video streaming by implementing a basic toy server in Rust. My question is: **Are the real time requirements of video streaming so stringent that I should not start with an async runtime like Tokio and stay as close to the metal as possible?**

My guess is an async runtime does not materially impact the streaming performance since the Jitsi videobridge uses JVM languages, and we're not really dealing with life or death mission critical use cases.

I also appreciate high-level advice and pointers to good learning resources for someone comfortable with Rust and close to systems level programming but lacks domain knowledge about video processing and streaming protocols.

---

### Post 33
**r/rust** · score=92 · comments=51 · upvote_ratio=0.83 · age=51d · [permalink](https://reddit.com/r/rust/comments/1sdslqy/distributing_a_closedsource_rust_library_with/)

**Distributing a closed-source Rust library with async - is there a viable path?**

Hi r/Rust Redditors,

I'm trying to figure out the best way to distribute a commercial Rust library as a compiled binary rather than source at the request of my employer. The library is heavily async (Tokio). 

Here's what I've found so far:

*   **cdylib + C ABI (.so + .h):** Works, stable across compiler versions, but you can't pass Futures or Streams across the boundary. Consumers lose native async integration. Fine for C/C++ consumers, not for Rust ones.
* **Pre-compiled .rlib:** 
   * Consumers get native Rust types, async works, but it's pinned to a specific rustc version (no stable ABI). 
   * Cargo has no native support for rlib dependencies (cargo#1139, open since 2015), so you end up using --extern via .cargo/config.toml which is a hack. 
   * rust-analyzer doesn't pick up crates declared this way, so no hover docs.
* **Standalone types crate + rlib:** 
   * Define the public types and doc comments in a source crate, ship the rlib separately for the actual implementations.
   * Consumer gets IDE support from the types crate. But the types in the source crate and the types in the rlib are different types to rustc, so they're incompatible. And orphan rules prevent adding impls across crate boundaries.
* **Private registry (ship source):** Everything works perfectly - async, IDE, docs. But you're handing over the source. Watermarking + legal terms are the protection, not technical measures.

Has anyone found a better approach? Specifically looking for something where:

  \- Consumers can .await streams 

  \- IDE hover docs and go-to-definition work

  \- Implementation source stays closed

  Or is "ship source via private registry + legal protection" genuinely the only viable path for async Rust ? If so, I can let them know but thought I'd ask here first in case someone has experience in this area?

Thanks!

---

### Post 34
**r/rust** · score=92 · comments=83 · upvote_ratio=0.83 · age=1484d · [permalink](https://reddit.com/r/rust/comments/ui7ayd/why_does_rust_not_have_a_standard_async_runtime/)

**Why does Rust not have a standard async runtime?**

Before Rust, I've used languages that have async capabilities as a part of whatever the runtime it's running in (.NET, NodeJS, Python, Dart). It's the first time that I've used a language that relies on third parties to provide an async runtime. I understand that async runtimes are separated so that it doesn't bloat the resulting binary if you don't need the feature but why does it not have a standard runtime even if you have to install it separately?

---

### Post 35
**r/rust** · score=92 · comments=0 · upvote_ratio=0.98 · age=233d · [permalink](https://reddit.com/r/rust/comments/1nznj8s/async_rust_with_tokio_io_streams_backpressure/)

**Async Rust with Tokio I/O Streams: Backpressure, Concurrency, and Ergonomics**

I just published a blog post about async I/O in Tokio — covering how backpressure, concurrency, and I/O loops interact under the hood.

If you’ve ever wondered why \`select!\` might block reads, or how to design ergonomic async streams in Rust, this might resonate.

Would love to hear feedback, alternative patterns, or war stories from folks building async systems.

---

### Post 36
**r/learnrust** · score=82 · comments=5 · upvote_ratio=0.93 · age=340d · [permalink](https://reddit.com/r/learnrust/comments/1lgyexn/learned_rust_by_building_a_redis_clone_from/)

**Learned Rust by building a Redis clone from scratch.**

I figured the best way to actually *learn* Rust was to build something real, so I decided to make a Redis-like database from scratch. It was a ton of fun and I learned a lot.

I wrote up my whole journey and thought I'd share it here. In the post, I get into some of the tricky (but fun) parts, like:

* Setting up a concurrent TCP server with Tokio.
* Juggling shared data between async tasks with `Arc<Mutex<T>>`.
* Figuring out a simple way to save data to disk using a "dirty" flag.

Full article is here if you want to see how it went: [https://medium.com/rustaceans/my-journey-into-rust-building-a-redis-like-in-memory-database-from-scratch-a622c755065d](https://medium.com/rustaceans/my-journey-into-rust-building-a-redis-like-in-memory-database-from-scratch-a622c755065d)

Let me know what you think! Happy to answer any questions about it.

---

### Post 37
**r/rust** · score=78 · comments=79 · upvote_ratio=0.69 · age=3267d · [permalink](https://reddit.com/r/rust/comments/6hkyet/dear_tokio_futures_and_async/)

**Dear Tokio, futures, and async**

I'm very sceptical of baking Tokio into the Rust language before it's been proven.  So far, the reception of Tokio by users has been quite mixed.  Complaints include overabstraction, complicated error messages due to massive compound types, and generally confusion.

I think Tokio is a great project and a very innovative way to build a networking framework.  Similar libraries in other languages have seen great adoption.

However the library and it's tower of abstractions as they stand have not found product market fit, yet.

The futures library is pretty new.  I think there  are not many users of it besides Tokio.  It can't possibly have been running in production anywhere for very long.

One of the great things about rust has been the rigor around adopting things into the language, in particular the insistence on ensuring they are fully baked, orthogonal to other features, elegant and useful.

This does not seem to be the reasoning around baking Futures into the language.  Rather, it seems like Important Rust People have tried something pretty experimental, and it hasn't completely worked out (though it does show promise).  Papering over the usability issues with language extensions would never happen if the authors were not key, trusted, accomplished Rust team members. 

The right thing is to admit the current situation, and try to reduce the project's scope to the bare useful essentials. Don't be in such a hurry to show success! You're doing something very difficult in a completely new way.  It's OK to iterate.

Trying to bake this in to core Rust is uncharacteristically premature.  Iterate for a while until the doubts are gone.  Don't  add any language extensions or force this down users throats until the library is good that there is massive demand for it.

---

### Post 38
**r/rust** · score=76 · comments=0 · upvote_ratio=0.96 · age=422d · [permalink](https://reddit.com/r/rust/comments/1jo8x8e/inside_scylladb_rust_driver_10_a_fully_async/)

**Inside ScyllaDB Rust Driver 1.0: A Fully Async Shard-Aware CQL Driver Using Tokio**

A look at the engineering challenges and design decisions behind ScyllaDB Rust Driver 1.0: a fully async shard-aware CQL driver using tokio. 

 \- API changes for safer serialization and zero-copy deserialization

 \- Lock-free histograms reducing metrics CPU overhead

 \- Rustls support eliminating OpenSSL dependency

 \- Redesigned paging API preventing common footguns

 \- Our battle with empty enums to prevent an exponential explosion in the number of compile-time checks (as in combinations of all features)

[https://www.scylladb.com/2025/03/31/inside-scylladb-rust-driver-1-0/](https://www.scylladb.com/2025/03/31/inside-scylladb-rust-driver-1-0/)

---

### Post 39
**r/rust_gamedev** · score=70 · comments=41 · upvote_ratio=0.96 · age=1397d · [permalink](https://reddit.com/r/rust_gamedev/comments/wc53za/learning_rust_udemy_course_giveaway/)

**Learning Rust? Udemy course giveaway.**

I love Rust, and I love collaborating with other Rustaceans! Come join in the fun! If you or your friend, classmate, coworker, family member, or acquaintance have been thinking about learning Rust, now is the time! My courses are short, content-rich, and entertaining (well, at least *I* think so 😉).

In celebration of the [Bevy 0.8 release](https://www.reddit.com/r/rust/comments/wc0sqc/bevy_08/) (today!), I'm repeating [last month's](https://www.reddit.com/r/rust/comments/vk191v/want_to_learn_rust/) giveaway and giving away my courses for free. The courses don't directly use/teach Bevy, but I'm using Bevy for my own indie game dev projects (follow me on [patreon](https://www.patreon.com/nathanstocks) or [twitter](https://twitter.com/nathanstocks) if you are interested in my game progress).

# The Free Stuff

The links below are each good for either 5 days or 1000 redemptions, whichever comes first. Last time we hit the 1000 redemptions in \~4 days, but that was in /r/rust ... so I don't know if we'll get the same exposure in this subreddit.

* [Ultimate Rust Crash Course](https://www.udemy.com/course/ultimate-rust-crash-course/?couponCode=BEVY08) (Free)
* [Ultimate Rust 2: Intermediate Concepts](https://www.udemy.com/course/ultimate-rust-2/?couponCode=BEVY08) (Free)

P.S. In the past, some folks have told me that they would rather pay full price. If you are that kind of person, then 1) Wow! Thank you! That's super generous of you. And 2) You can use these links to pay full price:  [first course](https://www.udemy.com/course/ultimate-rust-crash-course/?referralCode=AF30FAD8C6CCCC2C94F0), [second course](https://www.udemy.com/course/ultimate-rust-2/?referralCode=8ED694EBE5637F954414).

---

### Post 40
**r/rust** · score=69 · comments=77 · upvote_ratio=0.82 · age=695d · [permalink](https://reddit.com/r/rust/comments/1dsynnr/is_there_any_way_to_actually_debug_async_rust/)

**Is there any way to actually debug async Rust?**

I've been learning Rust for a bit of time using the "From zero to production" book, in which you make a web app, and I'm using the setup of vscodium + rust-analyzer + codelldb. Problem is, debugging any sort of async code (which is ALL code in a backend project), is an absolutely terrible experience: I get thrown out of the current statement into some random macro-expanded tokio code with no ability to look at anything. And no, using dbg! everywhere to dump all variables isn't debugging, not even close.

I may be setting high standards, but I'm coming from .NET where async is the default and debugging async code in all major IDEs (rider, VS) is as normal as sync code, so this is strange to me. The IDE experience overall seems just significantly worse, Rider was on a whole another level compared to vscodium (admittedly, never used vim so can't judge that).

---

### Post 41
**r/rust** · score=67 · comments=11 · upvote_ratio=0.92 · age=995d · [permalink](https://reddit.com/r/rust/comments/16amxqm/rust_chat_server_with_tui_client_an_async/)

**Rust Chat Server with TUI Client: An Async Adventure and Request for Feedback**

## Introduction

Hello Rust community! About a month ago, I started building a chat server and a TUI client to dive into Rust's async and concurrency features. Although it's not a monumental open-source contribution, I hope it serves as a non-trivial, full-stack example in Rust. I'm really looking to improve my skills and would greatly appreciate any insights or feedback from Rustaceans at all levels. Your perspectives are the most valuable part of this project for me.

[Rust Chat Server - Demo](https://i.redd.it/atd5b6tgkfmb1.gif)

## Project Overview

[Yengas/rust-chat-server](https://github.com/Yengas/rust-chat-server) is an anonymous chat server that organizes conversations into a global list of rooms. Similar to Discord but with a twist: it's anonymous, operates on a single server instance, and is ephemeral.

## Chat Server Components

1. **Comms Library**: This component defines events and commands for the server. It takes advantage of Cargo "features" to optionally compile TCP logic, and employs [Tokio Streams](https://tokio.rs/tokio/tutorial/streams) for robust, cancel-safe event and command streams.
2. **Server Binary**: Inspired by the Actor model, this server handles multi-room chats and orchestrates both room and user session management through distinct modules.
3. **TUI Client**: This terminal-based UI cleanly separates state management from rendering. Utilizing [Flux Architecture](https://facebookarchive.github.io/flux/docs/in-depth-overview/) principles and [ratatui-org/ratatui](https://github.com/ratatui-org/ratatui) for rendering.

I tried to maintain a strict architecture matching my use-case, instead of aiming for something generic. This approach allowed for a meaningful separation of concerns without additional complexity. I did not worry about scaling the server horizontally nor implementing the actor model / flux architecture perfectly.

## Experience and Performance

* Rust met my expectations by offering a syntax reminiscent of Typescript and Scala, along with asynchronous capabilities like green threads and channels similar to Golang. Meanwhile, it provided memory usage and binary footprint better than most of the languages I've worked with.
* The notion of cancel safety in asynchronous programming was new and surprising, though it didn't make things overly complicated.
* TUI development proved more time-consuming than anticipated. Being accustomed to web and React programming, structuring the TUI was a different ball game.
* On the performance front, I ran stress tests locally on my M2 Pro. Despite running stress test binary, server and TUI on the same machine; Rust and Tokio handled over 10k users. On a 4$ DigitalOcean VPS, I achieved **500k writes** and **1M reads**  (per minute) at 100% CPU utilization, running the stress test from another VPS.

## Conclusion

Due to my focus on immutability and message-passing, coding in Rust felt quite similar to my experiences with Typescript, Scala, and Golang. I'm really curious how those more experienced in Rust would tackle a similar project. I'm definitely looking forward to your insights on architecture, code structure, and quality!

Cheers!

---

### Post 42
**r/rust** · score=66 · comments=32 · upvote_ratio=0.86 · age=1106d · [permalink](https://reddit.com/r/rust/comments/13k2muf/in_rust_future_is_known_to_be_lazy_is_it_specific/)

**In Rust, Future is known to be lazy. Is it specific to tokio runtime?**

In Rust, calling an `async` function without `await` does NOT actually evaluate the function as `Future` is lazy.

For example, the code below does NOT print `hello` although the equivalent code in other languages (e.g. Dart) prints `hello`.

```rust
async fn g() {
    println!("hello");
}

async fn f() {
    g();
}

#[tokio::main]
async fn main() {
    f().await;
    std::thread::sleep(std::time::Duration::from_millis(1000));
}
```

Is this behavior guaranteed by the language level? Or, is it specific to `tokio` runtime?

For those who are interested: the equivalent code in Dart
```dart
import 'dart:io';

Future<void> g() async {
  print("hello");
}

Future<void> f() async {
  g();
}

void main() async {
  await f();
  sleep(Duration(seconds: 1));
}
```

---

### Post 43
**r/rust** · score=66 · comments=21 · upvote_ratio=0.95 · age=1498d · [permalink](https://reddit.com/r/rust/comments/u7xx0n/how_to_use_async_rust_for_nonio_tasks/)

**How to use async Rust for non-IO tasks?**

I'm working on a project that requires lots of small simulations to share a big shared resource: a GPU. Each similation repeatedly has a small job it wants to run, but it's more efficient if these jobs are batched before being sent off. Each simulation also has some CPU runtime cost to prepare the next job, so these should be run on a small threadpool. The GPU processing is a lot like IO, the CPU just has to sit around and wait for the result.

For some sense of scale, there are about 8 CPU cores running a total of 4000 jobs, and the GPU thread waits until there are 1024 jobs ready to go. I've got this system to work by manually writing out state machines and a bunch of crossbeam channel communication, but the code is a bit of a mess to say the least.

This seems exactly what async was designed for: multiplexing lots of small tasks onto a couple of threads in order to hide "IO" latency, while keeping the code almost as readable as blocking code.

I'm not sure how to actually go about implementing this: Most resources I find are about starting to use eg. tokio, its build-in threadpool and io worker threads, its existing futures etc. I'm not sure this is what I actually need, since I'm not doing any real IO. I should at least write my own Future, probably Waker, but do I need to write a thread pool that runs the tasks from scratch as well?

In short, I'm looking for some resources or a starting point on how to set up a more custom async system.

**Edit:**

It turns out everything was a lot simpler than I expected. tokio has `tokio::sync::oneshot::channel`, which easily allows you to communicate between a simple blocking thread that handles the GPU execution, and the async world.  This means it's not necessary to write a custom runtime, or even a Waker or Future at all. The futures crate has something similar if you want to avoid using tokio.

This small demo seems to work great: https://play.rust-lang.org/?version=stable&mode=debug&edition=2021&gist=23d94a7a29da67ed1bcb192e5a5830a7. I use the runtime builder so I can opt-out of the default IO and time theads tokio spawns.

This still requires a dedicated thread to block on the GPU and job collection, but that's fine since in practice you want only one or a few threads communicating with the GPU anyway.

Thanks everyone for the help!

---

### Post 44
**r/rust** · score=64 · comments=11 · upvote_ratio=0.96 · age=838d · [permalink](https://reddit.com/r/rust/comments/1amnbhp/asyncif_proofofconcept_async_keyword_generics_in/)

**async-if: proof-of-concept "async keyword generics" in stable Rust**

Following the post ["The bane of my existence: Supporting both async and sync code in Rust"](https://nullderef.com/blog/rust-async-sync/) from a couple of weeks ago, I wondered whether we could achieve something similar to ["keyword generics"](https://blog.rust-lang.org/inside-rust/2022/07/27/keyword-generics.html) in stable Rust.

Turns out, you can get pretty close with a couple of macros and a lot of traits, making code like this possible:

    #[async_if(A, alloc_with = bump)]
    async fn factorial<A: IsAsync>(bump: &bumpalo::Bump, n: u8) -> u64 {
        if n == 0 { 1 } else { n as u64 * factorial::<A>(bump, n - 1).await }
    }
    
    let bump = bumpalo::Bump::new();
    assert_eq!(factorial::<Synchronous>(&bump, 5).get(), 120);  // Synchronous.
    assert_eq!(bump.allocated_bytes(), 0);  // No need to box futures.
    
    assert_eq!(factorial::<Asynchronous>(&bump, 5).await, 120);  // Asynchronous.
    assert_ne!(bump.allocated_bytes(), 0);  // Boxed futures.

With a small example to wrap crate APIs gated by truly additive features:

    <Std as Time>::sleep(Duration::from_millis(100)).get();    // Synchronous.
    <Tokio as Time>::sleep(Duration::from_millis(100)).await;  // Asynchronous.

You can see how it's implemented [here](https://github.com/71/async-if). I'm curious what you all think about it. Note that it's kind of a proof of concept. Notably, `unsafe` is used in a couple of places and `Sync`/`Send` traits were a complete afterthought.

---

### Post 45
**r/rust_gamedev** · score=64 · comments=12 · upvote_ratio=0.98 · age=277d · [permalink](https://reddit.com/r/rust_gamedev/comments/1my52m2/insights_from_shipping_a_realtime_strategy_game/)

**Insights from Shipping a Real-Time Strategy Game with Rust**

Hi there, I am the developer of [HyperCoven](https://store.steampowered.com/app/3321850/HyperCoven/), an RTS with some unique ideas, that scales to a few thousand units.

Even disregarding the fact that it’s notoriously hard to make an RTS in a general purpose engine like Godot; I very much knew I wanted the "classic" unit behaviour of RTS of old. That means, no huddling of units into giant blobs; not even making way for other units. [(Cf.)](https://www.youtube.com/watch?v=kxx55e1ZQCY) So I set out to make my own engine. (Btw. if you love blobs, and overkill prevention, and all that, I have no idea why you wouldn’t just make an Sc2 custom map instead of trying to make an RTS in Unreal Engine.)

A friend prompted me to do a write-up of the development, so here goes, I hope I have something interesting to say.

# Logic Engine

Going to start by talking about the part that is to me the most interesting, which is the game logic itself. It lives in a library of its own now. That library knows nothing about user input, it only takes abstract RTS commands (e.g. "select units number 1,2,5" or "selected units should move to position 5x10"). It knows nothing about on-screen pixel positions either, it only talks in map coordinates. It does not do any timing either. That means the engine can run completely headless for replay validation. Or it can be tied into a front-end that will take care of rendering, timing, converting user inputs, etc.

The original motivation for splitting up libraries was that I started [embedding all assets](https://docs.rs/iftree/latest/iftree/) into the executable, and this somehow made code check times in the editor (I use emacs+LSP) unbearably slow. So I factored out the asset loading, later factored out the front-end (without assets) as well, leaving the engine alone, which is pretty neat. Whenever I change the engine library, I know that probably old replays will become incompatible. If I change the other libraries, I know replays stay working. (Replays have been tremendously useful, by the way, for reproducing engine bugs. A replay is obviously nothing but a list of ticks with their abstract RTS commands.)

I knew from the start what architecture I wanted to go for. Roughly speaking, the idea was to have agents (dyn method calls), and their signature would be, getting a readonly handle to the current game state, as well as a mut pointer to a structure containing desired "effects" the agent would wish to create on the game state. A basic effect would be "deal x damage to unit number n." After collecting all effects from agents, a singular piece of code would go over them all and actually apply them, mutating the game state.

This plan I had before I even picked Rust, but naturally it fits Rust well. Only problem is the agent cannot keep an actual pointer to "my own entity" that points into the game state itself; it has to keep an ID which is just an offset in a huge array containing all entities. So basically the very basic ECS idea. I never put a real ECS library into the project, but one might say that I have a hardcoded ECS with a few components by now. Most notable component is the main struct representing the entity (hit points, who controls it, a bunch of flags), but there is a few others on the side, for example to track recent damage taken (for aggro), some very technical state about unit movement, ... these additional states are kept in traditional maps, not in a "slot map" array, because they are on-off things that are not always needed for every unit.

The logic for queuing agent functions has grown very intricate. The idea from the start was that the function would return an offset, in game ticks, of when to call it again. This would give a very natural way to model "I am attacking, hitting the enemy every 10 ticks." Problems arise when trying to keep units responsive: If the user gives a new order, you don’t want to wait until the next agent invokation, you want to switch to the new order immediately. But if the new order is the same as the old one - you do not want to switch. Else you might be able to speed up attack timers by spamming attack command (had that bug often enough). For attacks, you can keep a simple reload timer, for movement it gets even more complicated. This took a lot of tweaks to get right. Now agents do not just return an offset, but also information on how they can be interrupted, if at all.

The agent code itself is a whole nother topic, naturally this is where the edge case bugs happen. I explicitly wanted it to be dyn functions, so that it could easily be anything, without having to adjust some huge state machine or enum with a new variant. But that also means, agent functions really cannot expect anything from the outside world. They have their own private state, but they do not in that sense "own" any entity: They have no exclusive write access to any piece of gamestate. On every invokation, they need to check, is the entity I am trying to steer still alive, is my objective still valid?

I tried to make a bunch of generic wrappers for these things, like an "attack execution" wrapper where you would plug in some other trait modeling the actual attack, while the wrapper would take care of checking target legality, and so on. Also for target aggro: There is some system whereby target selection methods (e.g. "nearby enemies") can be paired with actions (mostly attacks) that declare, via generics, that they can legally be applied to those targets... I got it working, but honestly it is a mess in terms of code that could be much improved. My main mistake was … there are now "contexts," so far, so good, a context is basically the parameter bundle telling an attack agent who is attacking whom, for example. So the agent says, my context will need to implement traits "Us" and "Them" - the point here is that one implementation of Them might be "HostileTarget" which invalidates the target once it’s no longer hostile, while another implementation might be "ForcedTarget" which invalidates the target only when it’s dead.

The mistake was trying (for days) to enable the contexts to store and supply direct pointers to game entities. It’s an insane lifetime mess. What I should have done is optimise the main entity struct to be small enough that cloning it doesn’t hurt. Very likely the compiler will elide the clone in 99% of cases, anyways, because we only have a readonly handle to the gamestate so there is not even a risk of aliasing any writes we do to a piece of entity data we (should have) cloned. I am just repeating this. Never try storing pointers in Rust if you don’t have to. Access through a slot ID is basically as cheap as access through a pointer, too.

Pathfinding. Probably the central topic to making an RTS? It easily takes up 90% of computation time in Hypercoven. Might as well not even bother optimising any of the other aspects?

I started out by using the aptly named [pathfinding](https://docs.rs/pathfinding/) crate and can only recommend it. Its generic A\* implementation is as good as can be. The nature of the Rust language and compiler means it can inline very aggressively; so even though it looks like you may have to build a Vec of reachable positions to return from "neighbours" function, the compiler will, in practice, very likely be able to inline it all and transform it into a simple loop over neighbour positions, that does no allocation at all. As it should be.

The only optimisation angle I eventually found is that this implementation naturally has to keep the graph of visited nodes in an associative map. It uses indexmap, which is as fast as can be for the generic case; but if you have an *actual* 2D grid represented in a large array, that large array will be faster. This is very use-case dependant; it’s not a generic graph.

This whole "we are pathfinding in a flat 2D space" also made me think about rolling my own pathfinding algorithm once, which was based on walking around obstacles, simply put. It did manage to outperform A\* quite nicely for finding any path, but for finding *a good* path it grew very, very complicated, and slow. I can only say, if you make a game, it is likely that you want A\*. If A\* is too slow, optimise it for your case. (Aside: I tried a few BinaryHeap implementations other than the std-lib one, and they all were much slower.)

By the way, this 2D space of ours is not so simple. A feature I hacked into the game quite early is that the map can "wrap around" infinitely. This is based on isometric coordinates, so you are leaving the map on the upper-left edge, appearing again on the lower-right edge, which is "the opposite side." The motivation for this was… the game is centered around the Witch King, the only unit that is truly yours. He walks around and captures Coven that produce units for you. Since you lose when the Witch King dies, I wanted to reduce the risk of him just getting cornered. Hence the idea of having no corners. (I was also motivated by it just appearing to be an incredibly dank idea.)

A\* actually covers this case perfectly. It doesn’t care at all about the shape of the world, or if the world even has any shape at all. (My custom algo would have grown incredibly more complex to account for it. Maybe impossible.)

The wrap-around is of course a modulus operation, but, as I learned, this is euclidean modulus and the default in most languages, including Rust (but not Ruby), is the other kind of modulus. Be that as it may be, this mod operation is actually costly, as it amplifies the pathfinding (needed for estimating distances) cost. I ended up using a very dumb "optimised" implementation which expects the value to be withing +/- 1 multiples of the length, to get around the costly CPU instructions. (Another approach would be to only permit map side lengths that are powers of 2 and doing a bit-AND based on that.)

# Frontend

I started out by using plain SDL2 ([Rust bindings](https://crates.io/crates/sdl2), which are very good) for all the user-interactive things. SDL2\_gfx, SDL2\_ttf... This gets you very far and could still easily power the whole project, it would just look a bit worse. The reason I looked into other options was wanting to use shaders for a few select things, like the fog of war. The initial fog of war I did, with SDL2, was just drawing a texture over every fogged tile. This is absolutely fine in terms of performance, because SDL2 automatically batches subsequent copies of the same texture into a single instanced draw-call. It just cannot be pixel-perfect (at every zoom level) for hexagons, which I used for the game’s tiles. I mean, for fog on rectangular tiles you don’t even need a texture, you can just draw rectangles. (Don’t try to make hexagons with SDL2\_gfx, it is very costly.)

Another problem with SDL2 was the [browser version](https://filmstars.itch.io/hypercoven) I eventually built. It was actually really easy with emscripten, took just a few days; I mean, it could have gone a lot quicker, if the rust-libc layer for emscripten wasn’t severely undermaintained and hence bug-ridden. Nobody really uses this target. Especially since wasm\_bindgen paradoxically does not work with emscripten, so you are in the browser but actually not, but you are also not on a real Unix, just a coarsely emulated one.

I will still recommend the SDL2+emscripten stack to anyone looking to make a simple 2D game and ship it in the browser, it really is extremely simple and robust, as long as you are doing basic stuff.

So eventually I began hacking a new browser version that would be based on winit and wgpu. [Winit](https://github.com/rust-windowing/winit) is basically a straight-up replacement for the user-input and window-creation parts of SDL. It’s decent. It supports both native and browser, so I got a native version based on winit as well, but it’s a bit jankier than SDL, so I am not shipping it and still maintaining both front-ends instead. Generally the event handling concept in winit is radically different, as it tries to "truly" support browsers and mobile OS, which makes the whole thing very asynchronous and request-based. You cannot just decide to do something, you have to request the OS layer to permit it. You cannot just draw, you have to request\_redraw(). This IS perfect in the browser and gives way smoother frames than the black magic done by emscripten to simulate synchronous draw on present() calls. But on an actual GAMING OS like Linux, the more fine-grained control of a custom SDL2 event loop is just nicer.

By the way, did you know that sleeping on Windows is not as accurate as one would like it to be? There is [a whole crate](https://crates.io/crates/spin_sleep) out there dedicated to nailing sleep times as best as possible across different OS. Very relevant to making game run smooth. But yeah, you cannot plug that into winit.

[wgpu](https://wgpu.rs/) is a library aiming to support a plethora of modern GPU back-ends (Metal, Vulkan, DirectX but also still OpenGL). The API is based on the upcoming WebGPU standard, and so, it does of course support WebGPU as well, which is a huge selling point in the browser, as it can do compute shaders and is generally more powerful than ye olde WebGL. The WebGPU JavaScript API is probably nice to work with, I wouldn’t know. The Rust version of the API did have the problem of some really silly lifetime requirements that made it very hard to achieve my goal, which was rewriting the SDL2 renderer on top of wgpu, so that I could easily swap it out. In Rust-SDL2, you have a Texture<'a>, but 'a is just the lifetime of the TextureCreator. It doesn’t really matter. When calling canvas.copy(texture, src, dst), you pass in &Texture<'a>. Eventually you call canvas.present(). All good. When trying to write the equivalent function on wgpu, it became .copy(texture: &'a Texture, src, dst), where 'a would have to hold until present(). That is because in wgpu you create a RenderPass object for this, and all resources referenced in the render pass need to outlive it. You can swap the RenderPass object out when calling present(), but you cannot really express this stupid lifetime requirement, nor was my code designed in a way that really guaranteed it. This is just a story from the trenches. The wgpu folks have since adjusted their API, and these lifetime requirements are now gone. (I still have to dispel the unholy rituals that were once used to satisfy them from my code.) At the same (?) time, wgpu performance has tanked for me in Firefox nightly on Linux, unfortunately. But WebGPU does work extremely well in Chrome on Windows. All other browser engines still fall back to WebGL, afaik.

# "Cache"

As time went on, I recognised the increasing complexity of actually displaying the game state. The main entity struct contained a bunch of fields which were only really relevant for displaying it. So I split off all that stuff into another layer, which lives outside the engine core. The engine still has to steer it: An attack agent must declare, with proper timing, the start of an attack animation. There is no other place really where it could be done. But this declaration is only written by the logic engine; it’s not read. The "cache" is reading and storing it.

It takes care of a whole large bunch of temporary information regarding entities, some of which information may be slightly massaged, or slightly incorrect, just to make the game look more sensible on screen. (It’s called cache because caches are always wrong.) The nice thing is that we can be sure that none of this incorrectness will affect the actual game logic. It’s just fudging on the display layer.

As the logic engine is running on a dedicated thread, we also have ample time on this display layer to do calculations, without ever lagging the game logic. There’s many things done here, most of it related to calculating pixels, caching some of that information for faster render times, ... and storing all sorts of debris that are not relevant to the game rules. Not just fallen units, but also doodads, ongoing explosions, etc. It’s very nice to have all this freedom and breathing room for the visuals.

# Menus

I’m not a UI guy, which is evidenced by this game for sure. I even dreaded making the HUD, though the HUD is really useful for playing the game, one must admit. For starting the game, it was all commandline to select gamemode and so on. Unfortunately that’s not within reason for the average player, so I eventually figured this really nice solution for a guy that can’t write UI like me, which is called "immediate mode UI" and a lot of fun. I’m using [egui](https://github.com/emilk/egui) specifically.

The problem is that you can’t easily integrate egui with an SDL2 application. So what I did was I built a launcher type thing, that would start the actual game as a different process. This was widely hated, it also turned out that it wouldn’t properly work with Steam, meaning the Steam ingame overlay and so on. Since I had moved to wgpu at that point, I was now able to integrate the whole egui launcher application into the main application, using the same wgpu setup to draw the menu or the game, depending. I even managed to get an overlay menu ingame work, that will render on the same render pass as the game, if it’s active.

The problem is, all this looks like crap. egui is nice to work with, it is relatively robust, it has some pre-made table component that is at least usable. But to custom-style it boils down to changing colors, corner angles, fonts. You can’t really "take over" the whole appearance. You can’t even put in textures from your game, really, unless you load them twice. If I were to do it all over again, I would try going for iced-rs, which promises more tedious UI-programming, but very slick integration with your existing renderer, you basically have full control.

# Multiplayer

Almost forgot about this one, since it’s basically the simplest part of the whole project. Multiplayer is just a distributed streaming replay. I’m using [ENet](http://enet.bespin.org/) to get the latency extra low. The server is completely game-agnostic, it just broadcasts the inputs received from players, and ticks the gamestate.

(I was at first trying to make it peer-to-peer, but really, don’t do this to yourself. At the very least, most people don’t even have an IpV4 address anymore these days, so they can’t port-forward even if they wanted to. (ENet Rust only works on IpV4.))

What’s more fickle is the lobby server, where you actually set up the game. This lobby server is like a little game or game engine of its own. It gets inputs (messages sent over websocket - [tokio/warp](https://docs.rs/warp) are the tech here) from connected would-be players, and has to serialise the application of requested mutations (create game lobby, join game lobby, kick player, etc.) onto its global state, while making sure that everyone who is connected also learns of the new state correctly, and so forth. I understand there’s a few generic solutions for this already out there - if I was looking for more features, I would definitely evaluate them. For now I am content to have not even a player sign-up, just a basic "connect here with any nickname, create or join a game, and start it. with chat." functionality.

# Closing

That’s as much as I could think of, for now. It was mostly a lot of fun, making the game. If you got questions, drop them in the comments.

---

### Post 46
**r/rust** · score=59 · comments=8 · upvote_ratio=0.95 · age=1174d · [permalink](https://reddit.com/r/rust/comments/11nyax9/bridging_async_and_sync_rust_code_a_lesson/)

**Bridging Async and Sync Rust Code - A lesson learned while working with Tokio**

Recently, while working on our [**GreptimeDB**](https://github.com/grepTimeTeam/greptimedb/) project, we encountered **an issue with calling asynchronous Rust code in a synchronous context.**

Our project is based on [**Tokio**](https://tokio.rs/), which conveniently encapsulates cooperative task running and scheduling in `.await` calls. However, users who are unfamiliar with the underlying principles may encounter issues and obstacles.

The problem came up when we had to execute some asynchronous code in an implementation of a trait defined in a third-party crate, which is, unfortunately, synchronous and we can't modify its definition.

After investigating and resolving the issue, we gained a deeper understanding of asynchronous Rust.

Below are some tips we summarized:

* Combining asynchronous code with synchronous code that can cause blocking is never a wise choice.
* When calling asynchronous code from a synchronous context, use `futures::executor::block_on` and spawn the async code to a dedicated runtime, because the former will block the current thread.
* If you have to call blocking synchronous code from an asynchronous context, it is recommended to use `tokio::task::spawn_blocking` to execute the code on a dedicated executor that handles blocking operations.

To learn detailed issue description and how we investigate and solve the problem, see the full article here: [https://greptime.com/blogs/2023-03-09-bridging-async-and-sync-rust](https://greptime.com/blogs/2023-03-09-bridging-async-and-sync-rust)

Have any thoughts or suggestions?  Feel free to comment below!

If you want to find a cool Rust project that is friendly for new starters to contribute, GreptimeDB may be a good one, do not hesitate to join our community on [Slack](https://greptime.com/slack)!

---

### Post 47
**r/rust** · score=57 · comments=15 · upvote_ratio=0.81 · age=1242d · [permalink](https://reddit.com/r/rust/comments/100oasp/an_idea_to_make_async_rust_more_intuitive_for/)

**An idea to make async Rust more intuitive for beginners**

My company has been adopting Rust, making heavy use of async and streams. I keep getting frustration from newer engineers at one particular pattern, that intuitively feels like it should work.

Here's a simple example:

    async fn print_async(message: &str) {
        tokio::task::spawn(async {
            println!("{message}");
        })
        .await
        .unwrap();
    }

The problem is that tokio's spawn function requires the future to be `'static`. This feels frustrating, as it's easy to think "I await right there in the function, so message will live long enough!"

## A possible solution?

I'm not even sure if this would be feasible, but could we add a way for the spawn function to associate the lifetime of the input future with the returned `JoinHandle`?

Instead of this:

    pub fn spawn<T>(future: T) -> JoinHandle<T::Output>
    where
        T: Future + Send + 'static,
        T::Output: Send + 'static;

The signature might be something like this:

    pub fn spawn<T>(future: T) -> JoinHandle<T::Output>
    where
        T: Future + Send + 'await,
        T::Output: Send + 'await;

The idea being that a reserved `'await` lifetime signals to rust that the future must live long enough for the returned `JoinHandle` to be awaited.  (We'd of course need to handle multiple return types, IntoFuture, and other problems, this syntax is just to convey the concept)

Something like this would be especially useful when working with streams, and would hopefully fill another of those "it feels like this should work" moments.

---

### Post 48
**r/rust** · score=55 · comments=10 · upvote_ratio=0.91 · age=329d · [permalink](https://reddit.com/r/rust/comments/1lqfla2/i_just_integrated_tokio_async_power_into_godot/)

**I just integrated tokio async power into Godot Engine**

Base on the great work of gdext project, I just implemented a comprehensive async function support to gdext, enabling Rust functions to leverage the full tokio ecosystem while providing seamless integration with GDScript through direct `Signal` return and native `await` syntax.

Currently you can use this function at https://github.com/AllenDang/gdext/, we've heavily used it in our current Godot game project, it works fantastically well!


```rust
#[derive(GodotClass)]
#[class(base=RefCounted)]
struct AsyncOperations;

#[godot_api]
impl AsyncOperations {
    #[async_func]
    async fn compute_fibonacci(n: u32) -> u64 {
        // Tokio delay support
        tokio::time::sleep(Duration::from_millis(100)).await;
        
        match n {
            0 => 0,
            1 => 1,
            _ => {
                // Recursive async computation
                fibonacci_helper(n).await
            }
        }
    }
    
    #[async_func]
    async fn http_request() -> i32 {
        // Full HTTP client support via reqwest
        match reqwest::get("https://httpbin.org/status/200").await {
            Ok(response) => response.status().as_u16() as i32,
            Err(_) => -1,
        }
    }
    
    #[async_func]
    async fn vector_multiply(input: Vector2) -> Vector2 {
        // Godot types work seamlessly
        tokio::time::sleep(Duration::from_millis(50)).await;
        Vector2::new(input.x * 2.0, input.y * 2.0)
    }
}
```

### **GDScript Usage**

```gdscript
extends RefCounted

func _ready():
    var ops = AsyncOperations.new()
    
    # Direct await - no helpers needed!
    var fib = await ops.compute_fibonacci(10)
    print("Fibonacci result: ", fib)
    
    var status = await ops.http_request()
    print("HTTP status: ", status)
    
    var vector = await ops.vector_multiply(Vector2(3.0, 4.0))
    print("Vector result: ", vector)  # (6.0, 8.0)
    
    # Multiple concurrent operations
    var start_time = Time.get_time_dict_from_system()
    var result1 = await ops.compute_fibonacci(8)
    var result2 = await ops.vector_multiply(Vector2(1.0, 2.0))
    var result3 = await ops.http_request()
    print("All results: ", [result1, result2, result3])
```

This implementation establishes async functions as a first-class feature in gdext, enabling powerful server-side logic, network operations, and concurrent processing while maintaining seamless integration with Godot's scripting environment.

---

### Post 49
**r/rust** · score=54 · comments=9 · upvote_ratio=0.92 · age=1319d · [permalink](https://reddit.com/r/rust/comments/y5p1i0/puff_a_framework_for_making_it_seamless_to_build/)

**Puff - A Framework for making it seamless to build a hybrid Rust/Python/Django application using greenlets and Tokio**

https://github.com/hansonkd/puff

Hello all, I wanted to share with you my experiment for the past few months. It's an attempt at unifying Rust and Python into a harmonious single framework with clear boundaries and safety. Puff has multi-node PubSub, WSGI, Redis, Postgres compatible Python libraries implemented in Rust built in.

The idea of Puff is that Python has some very mature web frameworks and ORMs like Django that can manage the database tables, generate Admin interfaces, and have lots and lots of documentation. So Puff wants to utilize those Python libraries, but provide a convenient way to optimize the critical part of the app without a bunch of tooling overhead. This framework provides structure to make this happen seamlessly.

Puff makes 100% of python packages and 100% of rust packages compatible with each other and only a line of code away.

At a high level, Puff runs python multiple concurrent functions on one thread using Greenlets and relies on Rusts' Tokio family of async functions to do any IO or blocking operations.

Puff can run an Axum server which can intercept requests in Rust before they make it to your WSGI application.

A killer feature of Puff is the powerful GraphQL engine. Puff's GraphQL interface allows you to return Django queries as SQL strings and offload all computation of the resulting data structures onto Tokio. Subscriptions with websockets are supported.

So far this is just an experiment, but I'm really excited about the potential. Rust and Python go together like peanut butter and jelly.

---

### Post 50
**r/rust_gamedev** · score=52 · comments=56 · upvote_ratio=0.97 · age=2236d · [permalink](https://reddit.com/r/rust_gamedev/comments/fzuv71/two_new_gamedev_libraries_turbulence_and_goggles/)

**Two new gamedev libraries: 'turbulence' and 'goggles'**

Hey all, it's been a while :)

I've been busy on a new project and haven't had a lot of time to do open source work, but I had some time recently and have decided to take some more parts out of it and release them as open source.

I have two new libraries: [turbulence](https://github.com/kyren/turbulence) and [goggles](https://github.com/kyren/goggles).

`turbulence` is the more interesting of the two, it is another attempt at a rust-based networking library for games.  The main thing I think that sets it apart is that it is async while being totally reactor, executor, and platform agnostic.  It is a library that just allows you to take a stream of unreliable, unordered packets and turn them into N independent unreliable, unordered or reliable, ordered streams of messages.

`goggles` is probably not as interesting, but it is an aggressively stripped down fork of `specs` / `shred` with more of the insides exposed.  My favorite part about `specs` is how easy it is to use just the parts of it that you actually need, but I wanted to go further.  For me, the functionality of `specs` that I needed was really just the entity allocator, a few storage types, `MaskedStorage`, and the Join system.  `goggles` is just that: the bare minimum pieces that you need to assemble your own ECS system, as independent as I could make them.

Any questions or feedback is welcome!

---

### Post 51
**r/rust** · score=51 · comments=5 · upvote_ratio=0.95 · age=101d · [permalink](https://reddit.com/r/rust/comments/1r5cpml/i_built_tokiofsm_proc_macro_for_compiletime/)

**I built tokio-fsm: proc macro for compile-time validated async state machines**

Tired of writing the same event loop + channel + timeout boilerplate for every stateful async workflow. tokio-fsm discovers states/events from your code and validates transitions at compile time. I am inspired by the work I found myself doing recently and thought there is a gap, plus I love compile-time macros.

```rust
#[fsm(initial = Idle)]
impl Connection {
    type Context = ConnectionCtx;
    type Error = std::io::Error;

    #[on(state = Idle, event = Connect)]
    async fn start(&mut self) -> Transition<Connecting> {
        Transition::to(Connecting)
    }

    #[on(state = Connecting, event = Success)]
    #[state_timeout(duration = "30s")]
    async fn connected(&mut self) -> Transition<Active> {
        Transition::to(Active)
    }
}
```

Invalid transitions = compile errors. Unreachable states = compile errors. Built-in timeouts, channels, background tasks.

**Realistic example:** [Axum order processing](https://github.com/abhishekshree/tokio-fsm/tree/main/examples/axum_fsm) showing multi-instance FSM management via HTTP.

- Crates: https://crates.io/crates/tokio-fsm
- Docs: https://docs.rs/tokio-fsm
- Repo: https://github.com/abhishekshree/tokio-fsm

**Looking for feedback on:**

- API ergonomics (does `#[on(state = X, event = Y)]` feel natural?)
- Missing features for real-world usage
- Documentation gaps

Issues/PRs welcome. Still learning Rust ecosystem best practices.

---

### Post 52
**r/rust** · score=51 · comments=32 · upvote_ratio=0.81 · age=368d · [permalink](https://reddit.com/r/rust/comments/1kukn9r/tokio_async_slow/)

**Tokio async slow?**

Hi there. I am trying to learn tokio async in rust. I did some custom benchmark on IO operations. I thought it should have been faster than sync operations, especialy when I spawn the concurrent taskt. but it isnt. The async function is two times slower than the sync one. See code here: [https://pastebin.com/wkrtDhMz](https://pastebin.com/wkrtDhMz) 

Here is result of my benchmark:  
`Async total_size: 399734198`

`Async time: 10.440666ms`

`Sync total_size: 399734198`

`Sync time: 5.099583ms`

---

### Post 53
**r/rust** · score=50 · comments=7 · upvote_ratio=0.93 · age=1086d · [permalink](https://reddit.com/r/rust/comments/142shj8/best_practice_for_constraining_an_async_block_to/)

**Best practice for constraining an `async` block to a single thread when using Tokio?**

Hey  🦀s,

Is there a best practice for forcing an `async` block to be run on a single system thread? ([C.f. this old GitHub thread.](https://github.com/tokio-rs/tokio/issues/1583))

I'm using CUDA from Rust, and every new thread I create has to be registered with CUDA. Thus I want to run `async` blocks that look like this:

    async move {
      register_thread();
      // Do CUDA stuff
    }

Thoughts:

1. Naively running this with `tokio::spawn` doesn't work because `tokio` might move my block between system threads at any yield point inside my block.
2. [`LocalSet`](https://docs.rs/tokio/latest/tokio/task/struct.LocalSet.html) doesn't work (for me) because it's not `Send` and thus my control code can't use `tokio::spawn`. [There's a workaround described in the docs](https://docs.rs/tokio/latest/tokio/task/struct.LocalSet.html#use-inside-tokiospawn) but I think it's too complicated.
3. [`block_in_place`](https://docs.rs/tokio/latest/tokio/task/fn.block_in_place.html) doesn't work (I think) because to run async code you need to call `Handle::current().block_on` which will hand the `async` block to the the original `tokio` runtime which may move it between system threads (IIUC).

So, my final solution is to just create a new single-threaded runtime inside a new system thread, like this:

    std::thread::spawn({
      move || {
        tokio::runtime::Builder::new_current_thread()
          .enable_all()
          .build()
          .unwrap()
          .block_on(async move {
            register_thread();
            // Do CUDA stuff
          });
      }
    });

Obviously this feels inelegant - I don't think I should be creating multiple `tokio` runtimes.

Anyone know the correct way to do this?

EDIT: I ended up using this solution:

```
tokio::task::spawn_blocking({
  move || {
    tokio::runtime::Handle::current().block_on(async move {
      register_thread();
      // Do CUDA stuff
    })
  }
});
```

---

### Post 54
**r/rust** · score=49 · comments=4 · upvote_ratio=0.93 · age=64d · [permalink](https://reddit.com/r/rust/comments/1s290fd/i_written_a_collection_of_miniassignments_with/)

**I written a collection of mini-assignments with solutions for learning Tokio and async Rust**

I've been deep-diving into the Tokio runtime, and to help solidify what I've learned, I started building a series of "mini-assignments" that I'm completing.

These are small, practical projects designed to be well-defined and contained within a single file - perfect for anyone who prefers learning by doing over just reading docs.

I've completed five assignments so far and am currently planning out the sixth. Each one focuses on a different core concept:

- Concurrent Web Fetcher
- Rate-Limited Task Queue
- Chat Server
- Graceful Shutdown
- Producer-Consumer Pipeline

**Example Assignment**

```text
// Assignment 1: Concurrent Web Fetcher
//
// Objective: Build a CLI tool that fetches multiple URLs concurrently and
// reports results.
//
// Requirements:
//
//  1. Accept a hardcoded list of at least 5 URLs (or take them from
//     command-line args - your choice)
//  2. Fetch all URLs concurrently using tokio::spawn and reqwest
//  3. For each URL, print:
//      - The URL
//      - The HTTP status code (or the error if the request failed)
//      - How long that individual request took
//  4. After all requests complete, print the total elapsed time
//  5. Handle errors gracefully — a single failed URL should not crash the
//     program
//
// Hints:
//
//  - You'll need to add tokio (with full features) and reqwest to your
//    Cargo.toml
//  - std::time::Instant is fine for timing
//  - Think about what type JoinHandle returns and how to collect results
//
// Grading criteria:
//
//  - All URLs fetched concurrently (not sequentially!)
//  - Errors are handled, not unwrap()'d
//  - Clean, idiomatic code
```

I'm sharing the repo for anyone else looking for a structured way to learn async Rust. If you have suggestions for other "assignments" that would be good for intermediate learners, feel free to share.

The solutions are posted, but you should try to implement them yourself first! :)

---

### Post 55
**r/rust** · score=48 · comments=10 · upvote_ratio=0.93 · age=1290d · [permalink](https://reddit.com/r/rust/comments/yv1r0x/i_wrote_a_status_bar_generator_to_learn_async/)

**I wrote a status bar generator to learn async Rust, and Rust continues to amaze me**

You can see the source code [here](https://github.com/julianandrews/yablocks). It's a tool for generating status bar output for text-based status bars like [dzen2](https://github.com/minos-org/dzen2), [xmobar](https://codeberg.org/xmobar/xmobar), or [lemonbar](https://github.com/LemonBoy/bar). Feedback welcome!

I've been programming in Rust a lot lately for hobby projects, but have a lot more experience working with Python, Typescript, and C++. There is zero chance I could have written anything half as reliable and correct any of those languages even given twice the time.

Highlights:

- Between `tokio` and `futures` I was able to write an event based system to handle data from any number of sources that was concise, efficient and easy to reason about.
- Rust bindings on low-ish level libraries like `rtnetlink` or `libpulse-binding` made it possible for me to discover and use the APIs mostly by looking at the types exposed on docs.rs. I shudder at the thought of trying to handle netlink messages without Rust's help.
- The borrow checker prevented me from making a ton of mistakes while implementing the pulse audio volume monitor. In C++ my code would have had some serious bugs, it would have taken me days to fix them, and I never would have been very confident I was doing it right. Pulse audio is complex and unforgiving, but Rust made it manageable.
- `serde` + `toml` made writing and parsing complicated config a joy.

I expected writing this in Rust to be a good experience, but I'm still shocked by just how easy it was. I've got exactly the program I set out to write, it works really well, and about the only downside is that I want to keep fiddling, but the program is pretty much just done. I've got nothing left to fiddle with!

---

### Post 56
**r/rust** · score=45 · comments=50 · upvote_ratio=0.88 · age=22d · [permalink](https://reddit.com/r/rust/comments/1t47l6y/rewriting_a_production_nodejs_backend_in_rust/)

**Rewriting a production Node.js backend in Rust (Axum + Tokio) — good idea for learning?**

Hi all,

I’m currently learning Rust and want to go beyond exercises and toy problems by working on something real.

I’ve already built a Medium-style blogging platform with a Node.js/Express backend. It includes things like Redis caching, background jobs (for syncing view counts), OAuth 2.0 authentication, and media handling via Cloudinary. The system is live and working well.

Instead of starting a fresh Rust project, I’m considering **rebuilding the backend using Axum + Tokio** as a way to deeply understand async Rust in a real-world scenario.

My goal isn’t to fix performance issues — it’s to learn how Rust handles:

* async execution and concurrency
* state management in a web server
* error handling compared to Node.js
* structuring a production-style backend

A few things I’m unsure about:

* Is rewriting an existing, working project a good way to learn Rust, or would starting from scratch be more effective?
* For those who’ve used Axum, are there any gotchas when coming from an Express/Node.js background?
* How different (or difficult) is async Rust compared to async/await in JavaScript in practice?
* Would you recommend rethinking the architecture entirely, or trying a closer “translation” first and iterating?

For reference:

* Live project: [https://dev-blog-post.vercel.app](https://dev-blog-post.vercel.app/)
* Repo: [https://github.com/Halloloid/Dev-Blog-Post](https://github.com/Halloloid/Dev-Blog-Post)

Would really appreciate honest feedback — even if the answer is ***this approach isn’t worth it***.

Thanks!

---

### Post 57
**r/rust** · score=45 · comments=8 · upvote_ratio=0.92 · age=512d · [permalink](https://reddit.com/r/rust/comments/1hqfjb1/bridging_async_and_sync_rust_code_a_lesson/)

**Bridging Async and Sync Rust Code — A lesson learned while working with Tokio**

(no body — link/image post)

---

### Post 58
**r/rust** · score=44 · comments=25 · upvote_ratio=0.88 · age=22d · [permalink](https://reddit.com/r/rust/comments/1t4oo77/portable_async_rust_abstraction_as_a_complement/)

**Portable Async Rust: abstraction as a complement to standardization**

I consult R&D teams on tech strategy. For them the biggest pain point seems to be vendor lock-in, they don't want to put serious money into something they don't own as a whole. And their common answer to that problem is *abstraction*.

This is the point where I used to heavily disagree, because I think we live in a world of over-abstraction at scale. Engineers build wrappers of wrappers of wrappers, and very soon we end up wrapped.

That doesn't correlate with my understanding of efficiency. From an efficiency standpoint there's only one real answer to vendor lock-in: **standardization**.

So I built a proof of concept around the question: *can abstraction be a complement to standardization, instead of a substitute for it?*

The bet: don't stack abstractions on top of other abstractions. Abstract on top of a **standard**. In async Rust, that standard is the `Future` trait. Tokio, Embassy and WASM all implement it. A thin trait layer over that one shared standard should be enough to make a single codebase portable across all three, with zero runtime cost.

# Proof of Concept

Four traits, no platform dependencies: `RuntimeAdapter` (identity), `Spawn` (task creation), `TimeOps` (clocks and sleep), `Logger` (structured output). A generic `Runtime` trait glues them together and is monomorphized away at compile time.

Portable code never imports a concrete adapter. It receives a `RuntimeContext<R>` and uses accessors:

    /// This async fn compiles unchanged for Tokio, Embassy and WASM.
    /// `R: Runtime` is the only bound. No platform imports.
    async fn heartbeat<R: Runtime>(ctx: RuntimeContext<R>) {
        let time = ctx.time();
        let log  = ctx.log();
        
        let start = time.now();
        loop {
            time.sleep(time.secs(5)).await;
            let uptime = time.duration_since(time.now(), start);
            log.info(&format!("alive — uptime: {:?}", uptime));
        }
    }

`ctx.time().sleep(...)` resolves at compile time to `tokio::time::sleep` or `embassy_time::Timer::after` — no dynamic dispatch, no vtable. The abstraction disappears in the binary.

Two trade-offs I'm not yet happy with:

1. `Send + Sync` **bounds leak into single-threaded targets.** The traits are designed for the most demanding target (multi-threaded Tokio), so Embassy and WASM need scoped `unsafe impl Send/Sync` in their adapter crates, justified by the single-threaded executor contract.
2. **Dynamic spawning on a static executor.** Embassy is statically declared by design (`#[embassy_executor::task]`, fixed pool size). To accept arbitrary boxed futures we use a generic task runner with `Pin::new_unchecked` — sound because the boxed future is owned and never moved after pinning, but it does push against Embassy's idiom.

The cleaner long-term fix for both is upstream: a `Spawn` abstraction in the `futures` ecosystem and Embassy gaining a dynamic task variant. Until then, the adapter layer carries the weight.

The PoC is open source. Happy to share the repo and the running setup — ~~DM me~~.

**Edit:** repo for those asking, the Embassy adapter is the most interesting one (where the static-pool trade-off shows up): [https://github.com/aimdb-dev/aimdb/tree/main/aimdb-embassy-adapter/src](https://github.com/aimdb-dev/aimdb/tree/main/aimdb-embassy-adapter/src)

What's your take on *abstraction as a complement to standardization?*

---

### Post 59
**r/rust_gamedev** · score=44 · comments=1 · upvote_ratio=0.98 · age=1354d · [permalink](https://reddit.com/r/rust_gamedev/comments/xbb2t5/progress_update_for_game_server_emulator/)

**Progress update for game server emulator**

(no body — link/image post)

---

### Post 60
**r/rust** · score=43 · comments=20 · upvote_ratio=0.81 · age=363d · [permalink](https://reddit.com/r/rust/comments/1kytg48/do_tasks_in_rust_get_yielded_by_the_async_runtime/)

**Do tasks in rust get yielded by the async runtime?**

Imagine you have lots of tasks that spend most of their time waiting on IO, but then a few that can hog cpu for seconds at a time, will the async runtime (assume tokio) yield them by force even if they dont call .await? If not they will hog the whole thread correct? Also if they do get yielded by force how is this implemented at a low level in say linux?

---

### Post 61
**r/rust_gamedev** · score=43 · comments=9 · upvote_ratio=0.98 · age=753d · [permalink](https://reddit.com/r/rust_gamedev/comments/1cka6n8/informal_rust_gamedev_in_2024_survey_results/)

**Informal Rust Gamedev in 2024 Survey Results**

Hi! I ran the survey that I [previously posted](https://www.reddit.com/r/rust_gamedev/comments/1cg5oc5/informal_survey_for_rust_game_dev_in_2024_what/) for 5 days, and with 410 responses, we now have results! The [full results](https://docs.google.com/spreadsheets/d/1wU4OS06w7qDSv9ONSTRbOkT5DNZt7_SRTeWYz1ar9p8/edit?usp=sharing) are available if you want to dig through them or do some proper analysis. Ping me if you do and I'll promote it!  


Take all of these findings with a fairly grain of salt: the sampling strategy is ad hoc, I spent about 30 minutes designing the survey, the graphs are absolutely terrible, and there's no statistical analysis. Still, interesting to see!  


Brief summary with very rough percentages:  


* 20% of respondents are still learning, 30% are hobbyists with a serious project, 10% just use Rust to make game engines, 20% are commercial Rust game devs in some form, and 10% or so use Rust gamedev tools for not games (hi Foresight Spatial Labs!)
* 70% of respondents use Bevy, about 20% use no engine or a custom engine of some sort, 3% use macroquad, and all other engines are below 1%
* Problems were rated 0-5, where 0 was least severe and 5 was most severe

  
| **Problem**                                                | **Average severity** |
|------------------------------------------------------------|----------------------|
| Missing features in the engine I use                       |                 2.48 |
| Long compile and iteration times                           |                 2.47 |
| Poor tooling for artists and game designers                |                 2.31 |
| Inadequate learning materials or docs                      |                 2.01 |
| Problems in platform-abstracting crates like winit or wgpu |                 1.38 |
| Problems with Rust itself (other than compile times)       |                 1.32 |
| Immature mobile support                                    |                 1.28 |
| Lack of console support                                    |                 1.12 |
| Immature web support                                       |                 1.10 |
| Bugs in the engine I use                                   |                 0.91 |
| Difficulty hiring experts who know Rust                    |                 0.65 |
| Poor performance                                           |                 0.59 |
| Difficulty paying to get open source problems fixed        |                 0.55 |


* What would you improve about Rust itself is the most chaotic question. Some common responses focused on the orphan rule, long compile times, variadics, better scripting or hot reloading support, less painful async and better delegation functionality. Go check the spreadsheet for the full list of answers to debate!

---

### Post 62
**r/rust** · score=40 · comments=15 · upvote_ratio=0.85 · age=368d · [permalink](https://reddit.com/r/rust/comments/1kui91y/nx9dnsserver_is_a_highperformance_fully/)

**nx9-dns-server is a high-performance, fully RFC-compliant authoritative DNS server, purpose-built to serve the any domain and its subdomains. This server is implemented in Rust, leveraging modern async networking and a robust SQLite backend for DNS record management.**

# nx9-dns-server
- **LINK** : https://github.com/thakares/nx9-dns-server

**nx9-dns-server** is a high-performance, RFC-compliant authoritative DNS server implemented in Rust. It is designed for any domain (e.g., `anydomain.tld`), supporting a wide range of DNS record types, DNSSEC, and robust operational features. The server is optimized for reliability, security, and ease of deployment in production environments.

---

## Features

- **Authoritative DNS**: Serves authoritative responses for all queries to your domain (e.g., `anydomain.tld`).
- **Multi-Record Support**: Handles A, AAAA, MX, NS, SOA, PTR, TXT, and CNAME records.
- **DNSSEC Ready**: Supports DNSSEC key management and secure record signing.
- **High Performance**: Asynchronous networking (UDP/TCP) via Tokio for handling thousands of concurrent queries.
- **RFC Compliance**: Strict adherence to DNS protocol standards for interoperability.
- **Extensible Storage**: Uses SQLite for DNS record storage, allowing easy updates and migrations.
- **Easy Deployment**: Includes deployment and update scripts for smooth operational workflows.
- **Comprehensive Logging**: Integrates with `env_logger` for detailed runtime diagnostics.
- **Web Interface**: (Coming soon) Administrative web UI for DNS record management.
- **API Service**: (Coming soon) RESTful API service for programmatic DNS record management.
- **User Management**: (Coming soon) Multi-user access control with role-based permissions.

---

## Architecture

- **Language**: Rust (2021 edition)
- **Async Runtime**: [Tokio](https://tokio.rs/)
- **Database**: SQLite via [rusqlite](https://crates.io/crates/rusqlite)
- **Logging**: [log](https://crates.io/crates/log) and [env_logger](https://crates.io/crates/env_logger)
- **Error Handling**: [thiserror](https://crates.io/crates/thiserror)
- **DNSSEC**: Built-in support for key loading and RRSIG/DS/DNSKEY records
- **Web Framework**: (Coming soon) [Rocket](https://rocket.rs/) or [Axum](https://github.com/tokio-rs/axum) for UI and API endpoints
- **Authentication**: (Coming soon) JWT-based authentication and role-based authorization
- **Containerization**: Docker support with Alpine Linux for minimal footprint
- **Cross-Compilation**: Support for building from Debian to Alpine Linux (musl) target

---

## DNS Record Management

DNS records are managed in an SQLite database (`dns.db`). The schema supports multiple records per domain and type, and can be easily updated using SQL scripts.

**Example schema (`dns_records.sql`):**
```sql
CREATE TABLE IF NOT EXISTS dns_records (
  domain TEXT NOT NULL,
  record_type TEXT NOT NULL,
  value TEXT NOT NULL,
  ttl INTEGER DEFAULT 3600,
  PRIMARY KEY (domain, record_type, value)
) WITHOUT ROWID;
```

**Sample records:**
```sql
INSERT OR REPLACE INTO dns_records VALUES
('anydomain.tld', 'A', '203.0.113.10', 3600),
('anydomain.tld', 'MX', '10 mail.anydomain.tld', 3600),
('anydomain.tld', 'NS', 'ns1.anydomain.tld', 3600),
('anydomain.tld', 'NS', 'ns2.anydomain.tld', 3600),
('anydomain.tld', 'SOA', 'ns1.anydomain.tld hostmaster.anydomain.tld 1 10800 3600 604800 86400', 3600),
('anydomain.tld', 'TXT', '"v=spf1 a mx ~all"', 3600),
('www.anydomain.tld', 'A', '203.0.113.10', 3600);
```

## DNSSEC Support

- **Key Management**: DNSSEC keys are loaded from environment-configured paths.
- **Record Signing**: Supports RRSIG, DS, and DNSKEY records for secure, signed DNS responses.
- **Preprocessing**: Key files can be preprocessed using provided scripts before deployment.

---

## How to Create `DNSSEC_KEY_FILE`

To enable DNSSEC for `nx9-dns-server`, you need to generate a DNSSEC key pair and provide the public key file to the server via the `DNSSEC_KEY_FILE` environment variable. Here's how you can do it using [BIND's dnssec-keygen tool](https://bind9.readthedocs.io/en/latest/reference.html#dnssec-keygen):

### 1. Install `dnssec-keygen`

On most Linux systems, you can install it via the package manager:

```bash
sudo apt-get install bind9-dnsutils   # Debian/Ubuntu
# or
sudo yum install bind-utils           # CentOS/RHEL
```

### 2. Generate DNSSEC Key Pair

Run the following command to generate a 2048-bit RSA key for your domain (replace `anydomain.tld` with your actual domain):

```bash
dnssec-keygen -a RSASHA256 -b 2048 -n ZONE anydomain.tld
```

- This will produce two files in your current directory:
  - `K.+008+.key` (public key)
  - `K.+008+.private` (private key)

### 3. Set the `DNSSEC_KEY_FILE` Environment Variable

Copy the public key file (`.key`) to your server's key directory (e.g., `/var/nx9-dns-server/`):

```bash
cp Kanydomain.tld.+008+24550.key /var/nx9-dns-server/
```

Then, set the environment variable in your deployment environment or systemd service:

```bash
export DNSSEC_KEY_FILE="/var/nx9-dns-server/Kanydomain.tld.+008+24550.key"
```

Or in your systemd unit file:
```
Environment="DNSSEC_KEY_FILE=/var/nx9-dns-server/Kanydomain.tld.+008+24550.key"
```

### 4. (Optional) Preprocess the Key

If your deployment uses a preprocessing script (as referenced in your `deploy.sh`), run:

```bash
sudo chmod +x /var/nx9-dns-server/preprocess-key.sh
sudo -u dnsuser /var/nx9-dns-server/preprocess-key.sh
```
This may normalize the key format or permissions as required by your server.

### 5. Restart the DNS Server

After setting the key file, restart your DNS server to load the new key:

```bash
sudo systemctl restart dns-server.service
```

### 6. Verify DNSSEC is Working

Use the provided `dnscheck.sh` script or `dig` to verify DNSSEC records:

```bash
bash dnscheck.sh
# or manually:
dig @localhost anydomain.tld DNSKEY +dnssec
```

**Note:**  
- Keep your `.private` key file secure and never expose it publicly.
- Only the `.key` (public) file should be referenced by the server.
- The server will load and use the public key for signing DNS responses.

---

## Deployment

### Traditional Deployment

Deployment is automated and robust, using the provided [`deploy.sh`](deploy.sh) script. This script handles permissions, key preprocessing, SOA updates, binary replacement, and service management.

**Typical deployment steps:**
```bash
#!/bin/bash

set -e

SRC_BIN="/home/youruser/apps/your-ddns/dns_server"
DEST_DIR="/var/nx9-dns-server"
DEST_BIN="$DEST_DIR/dns_server"
PREPROCESS_SCRIPT="$DEST_DIR/preprocess-key.sh"
SOA_UPDATE_SCRIPT="$DEST_DIR/soa-update.sh"

echo "🔐 Fixing permissions and running preprocess..."
sudo chmod +x "$PREPROCESS_SCRIPT"
sudo -u dnsuser "$PREPROCESS_SCRIPT"

echo "🛠 Updating SOA record..."
sudo chown dnsuser:dnsuser "$SOA_UPDATE_SCRIPT"
sudo chmod +x "$SOA_UPDATE_SCRIPT"
sudo -u dnsuser "$SOA_UPDATE_SCRIPT"

echo "📄 Verifying processed.key content..."
sudo cat "$DEST_DIR/processed.key"

echo "🛑 Stopping DNS server..."
sudo systemctl stop dns-server.service

echo "📦 Deploying new dns_server binary..."
sudo cp "$SRC_BIN" "$DEST_BIN"
sudo chown dnsuser:dnsuser "$DEST_DIR"

echo "🔁 Reloading systemd and restarting service..."
sudo systemctl daemon-reload
sudo systemctl restart dns-server.service

echo "📈 Checking service status..."
sudo systemctl status dns-server.service
```
See [`deploy.sh`](deploy.sh) for the full deployment script.

### Docker Deployment

We provide a Docker-based deployment option using Alpine Linux for a minimal and secure container.

#### Dockerfile

```Dockerfile
# Build stage
FROM rust:1.72-slim-bookworm AS builder

# Install necessary build dependencies
RUN apt-get update && apt-get install -y \
    musl-tools \
    build-essential \
    pkg-config \
    libssl-dev \
    && rm -rf /var/lib/apt/lists/*

# Add support for cross-compilation to Alpine
RUN rustup target add x86_64-unknown-linux-musl

# Create a new empty project
WORKDIR /app
COPY . .

# Build the project with musl target
RUN cargo build --target x86_64-unknown-linux-musl --release

# Runtime stage
FROM alpine:3.18

# Install runtime dependencies
RUN apk --no-cache add ca-certificates sqlite tzdata

# Create a non-root user for running the application
RUN addgroup -S dns && adduser -S dnsuser -G dns

# Create necessary directories
RUN mkdir -p /var/nx9-dns-server /var/log/nx9-dns-server /etc/nx9-dns-server
RUN chown -R dnsuser:dns /var/nx9-dns-server /var/log/nx9-dns-server /etc/nx9-dns-server

# Copy the compiled binary
COPY --from=builder /app/target/x86_64-unknown-linux-musl/release/dns_server /usr/local/bin/
RUN chmod +x /usr/local/bin/dns_server

# Copy configuration files
COPY --from=builder /app/conf/dns_records.sql /etc/nx9-dns-server/
COPY --from=builder /app/conf/dns.db.sample /etc/nx9-dns-server/

# Expose DNS ports
EXPOSE 53/udp 53/tcp
# Expose Web UI port
EXPOSE 8080/tcp
# Expose API port
EXPOSE 8081/tcp

# Set working directory
WORKDIR /var/nx9-dns-server

# Switch to non-root user
USER dnsuser

# Command to run the application
CMD ["/usr/local/bin/dns_server"]
```

#### Building the Docker Image

```bash
# Clone the repository
git clone https://github.com/thakares/nx9-dns-server.git
cd nx9-dns-server

# Build the Docker image
docker build -t nx9-dns-server:latest .
```

#### Running the Container

```bash
# Run with basic configuration
docker run -d --name nx9-dns \
  -p 53:53/udp -p 53:53/tcp \
  -p 8080:8080 -p 8081:8081 \
  -v /path/to/dns.db:/var/nx9-dns-server/dns.db \
  -v /path/to/keys:/etc/nx9-dns-server/keys \
  -e DNS_BIND=0.0.0.0:53 \
  -e DNS_DB_PATH=/var/nx9-dns-server/dns.db \
  -e DNSSEC_KEY_FILE=/etc/nx9-dns-server/keys/Kanydomain.tld.key \
  -e WEB_UI_BIND=0.0.0.0:8080 \
  -e API_BIND=0.0.0.0:8081 \
  nx9-dns-server:latest
```

#### Using Docker Compose

For more complex deployments, a `docker-compose.yml` file is recommended:

```yaml
version: '3.8'

services:
  dns:
    image: nx9-dns-server:latest
    container_name: nx9-dns
    ports:
      - "53:53/udp"
      - "53:53/tcp"
      - "8080:8080"
      - "8081:8081"
    volumes:
      - ./data/dns.db:/var/nx9-dns-server/dns.db
      - ./keys:/etc/nx9-dns-server/keys
      - ./logs:/var/log/nx9-dns-server
    environment:
      - DNS_BIND=0.0.0.0:53
      - DNS_DB_PATH=/var/nx9-dns-server/dns.db
      - DNSSEC_KEY_FILE=/etc/nx9-dns-server/keys/Kanydomain.tld.key
      - DNS_FORWARDERS=8.8.8.8:53,1.1.1.1:53
      - DNS_NS_RECORDS=ns1.anydomain.tld.,ns2.anydomain.tld.
      - WEB_UI_BIND=0.0.0.0:8080
      - API_BIND=0.0.0.0:8081
    restart: unless-stopped
```

To run with Docker Compose:

```bash
docker-compose up -d
```

---

## Configuration

Configuration is environment-driven and highly flexible.

**Key environment variables:**
- `DNS_BIND`: Bind address (default: `0.0.0.0:53`)
- `DNS_DB_PATH`: Path to the SQLite database (default: `dns.db`)
- `DNSSEC_KEY_FILE`: Path to DNSSEC key file
- `DNS_FORWARDERS`: Comma-separated list of upstream DNS resolvers
- `DNS_NS_RECORDS`: Comma-separated list of NS records
- `DNS_CACHE_TTL`: Cache TTL in seconds
- `WEB_UI_BIND`: Bind address for web interface (default: `127.0.0.1:8080`)
- `API_BIND`: Bind address for API service (default: `127.0.0.1:8081`)
- `AUTH_SECRET`: Secret key for JWT token signing
- `ADMIN_PASSWORD`: Initial admin password (only used if no users exist)

**Example:**
```bash
export DNS_BIND="0.0.0.0:53"
export DNS_DB_PATH="/var/nx9-dns-server/dns.db"
export DNSSEC_KEY_FILE="/var/nx9-dns-server/Kanydomain.tld.+008+24550.key"
export DNS_FORWARDERS="8.8.8.8:53,1.1.1.1:53"
export DNS_NS_RECORDS="ns1.anydomain.tld.,ns2.anydomain.tld."
export WEB_UI_BIND="0.0.0.0:8080"
export API_BIND="0.0.0.0:8081"
export AUTH_SECRET="your-secure-random-string-here"
```

---

## Testing & Diagnostics

A suite of shell scripts is provided for diagnostics and record verification:

- **dnscheck.sh**: Runs a series of `dig` queries for all major record types and DNSSEC.
- **dns_dump.sh**: Dumps all record types for a given domain.
- **api_test.sh**: (Coming soon) Tests the API endpoints with sample requests.
- **performance_test.sh**: (Coming soon) Benchmarks server performance under load.

**Example usage:**
```bash
bash dnscheck.sh
bash dns_dump.sh anydomain.tld
```

---

## Roadmap

Our planned features and improvements:

### Short-term (1-3 months)
- [x] Core DNS server functionality
- [x] DNSSEC implementation
- [ ] Web UI development (in progress)
- [ ] RESTful API service (in progress)
- [ ] User management system (planning)
- [ ] Docker container support

### Medium-term (3-6 months)
- [ ] Clustered deployment support
- [ ] Metrics and monitoring integration (Prometheus)
- [ ] Zone transfer (AXFR/IXFR) support
- [ ] Dynamic DNS update protocol (RFC 2136)
- [ ] DNSSEC key rotation automation
- [ ] Kubernetes Helm charts for enterprise deployment

### Long-term (6+ months)
- [ ] Secondary/slave DNS server support
- [ ] Geo-based DNS responses
- [ ] DNS over HTTPS (DoH) support
- [ ] DNS over TLS (DoT) support
- [ ] Record templating system

---

## Contributing

Contributions, bug reports, and feature requests are welcome! Please open issues or pull requests via GitHub.

### Priority Contribution Areas
We're actively seeking contributions in these areas:

1. **Web UI Development**: Frontend components and integration with the backend
2. **API Service**: RESTful API implementation for DNS record management
3. **User Management**: Authentication, authorization, and user interface
4. **Documentation**: Improving guides and examples
5. **Testing**: Unit tests, integration tests, and automated CI pipelines

### How to Contribute
1. Fork the repository
2. Create a feature branch: `git checkout -b feature/amazing-feature`
3. Commit your changes: `git commit -m 'Add some amazing feature'`
4. Push to the branch: `git push origin feature/amazing-feature`
5. Open a Pull Request

Please see [CONTRIBUTING.md](CONTRIBUTING.md) for detailed contribution guidelines.

---

## License

This project is licensed under the [GNU General Public License v3.0 (GPLv3)](LICENSE).

---

## Acknowledgements

- [Tokio](https://tokio.rs/) for async runtime
- [rusqlite](https://crates.io/crates/rusqlite) for SQLite integration
- [dig](https://linux.die.net/man/1/dig) for DNS diagnostics
- Community contributors and supporters

---

**nx9-dns-server** is developed and maintained by Sunil Purushottam Thakare <sunil@thakares.com>.  
For more information, see the source code or contact the maintainer via GitHub.

---

**Tip:**  
Replace `anydomain.tld` with your actual domain throughout the configuration and database files.

---

### Post 63
**r/rust** · score=37 · comments=6 · upvote_ratio=0.86 · age=274d · [permalink](https://reddit.com/r/rust/comments/1n13nld/announcing_yfinancers_a_modern_async_rust_client/)

**Announcing yfinance-rs: A modern, async Rust client for the Yahoo Finance API**

Hey r/rust!

I'm excited to share a crate I've been working on, **yfinance-rs**, a new, ergonomic client for the unofficial Yahoo Finance API.

My goal was to create a library that feels familiar to users of the popular Python `yfinance` library but is built from the ground up to leverage the safety and performance of asynchronous Rust. It's designed to be a reliable tool for everything from simple stock price lookups to more complex financial data analysis. The underlying API is publicly accessible, meaning you can start pulling data immediately with **no registration or API keys required**.

---

## Key Features

I tried to make it as comprehensive and resilient as possible:

* **Modern Async API**: Built on `tokio` and `reqwest`.
* **High-Level `Ticker` Interface**: A simple, powerful way to access all data for a single symbol (e.g., `Ticker::new(client, "AAPL")`).
* **Comprehensive Data Coverage**:
    * Historical OHLCV data with automatic price adjustments.
    * Multi-symbol concurrent downloads (`DownloadBuilder`).
    * Company profiles, financials (income, balance, cash flow), and corporate calendars.
    * Options chains and expiration dates.
    * Analyst ratings, holder information, and ESG scores.
    * Latest news articles and press releases.
* **Real-time Streaming**: Get live quote updates via WebSockets, with an automatic fallback to HTTP polling if the connection fails.
* **Robust Scraping**: For data not available in the JSON API (like company profiles), it uses a resilient, multi-strategy scraping system to avoid breaking when Yahoo updates their site layout.
* **Ergonomic Builders**: Fluent builders for constructing complex queries for historical data, news, search, and more.

---

## Quick Start

Getting started is simple. Here's how you can fetch the latest price and 6 months of history for Apple:

```rust
use yfinance_rs::{Interval, Range, Ticker, YfClient};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let client = YfClient::default();
    let ticker = Ticker::new(client, "AAPL".to_string());

    // Get the latest quote
    let quote = ticker.quote().await?;
    println!("Latest price for AAPL: ${:.2}", quote.regular_market_price.unwrap_or(0.0));

    // Get historical data for the last 6 months
    let history = ticker.history(Some(Range::M6), Some(Interval::D1), false).await?;
    if let Some(last_bar) = history.last() {
        println!("Last closing price: ${:.2} on {}", last_bar.close, last_bar.ts);
    }

    Ok(())
}
```

---

## Streaming Example

You can also easily stream real-time updates for multiple tickers:

```rust
use yfinance_rs::{StreamBuilder, StreamMethod};
use tokio::time::{self, Duration};

async fn stream_quotes() -> Result<(), Box<dyn std::error::Error>> {
    let client = yfinance_rs::YfClient::default();
    
    println!("Streaming real-time quotes for MSFT and GOOG...");
    let (handle, mut receiver) = StreamBuilder::new(&client)?
        .symbols(vec!["MSFT", "GOOG"])
        .method(StreamMethod::WebsocketWithFallback)
        .start()?;

    let stream_task = tokio::spawn(async move {
        while let Some(update) = receiver.recv().await {
            println!("[{}] {} @ {:.2}", update.ts, update.symbol, update.last_price.unwrap_or_default());
        }
    });

    // Stop the stream after 15 seconds.
    time::sleep(Duration::from_secs(15)).await;
    handle.stop().await;
    
    Ok(())
}
```

---

## Links

The crate is open source and available now. Any feedback, suggestions, or bug reports would be a huge help.

* **Crates.io**: [https://crates.io/crates/yfinance-rs](https://crates.io/crates/yfinance-rs)
* **GitHub**: [https://github.com/gramistella/yfinance-rs](https://github.com/gramistella/yfinance-rs)
* **Docs.rs**: [https://docs.rs/yfinance-rs](https://docs.rs/yfinance-rs)

Thanks for checking it out!

---

### Post 64
**r/rust** · score=36 · comments=35 · upvote_ratio=0.92 · age=2314d · [permalink](https://reddit.com/r/rust/comments/etsnh8/futures_and_tokio_and_asyncstd_having_duplicate/)

**`futures` and `tokio` (and `async-std`) having duplicate traits and functionality?**

I have noticed that `futures`, `tokio`, and `async-std` all have large amounts of overlapping/duplicate functionality. They all have their own `Stream` trait and their own async i/o traits. Why? And how well do they interoperate?

They also all provide executors, both single and multi threaded. How to choose? Why so many competing implementations?

I am using `tokio` because it seems to have the most mature support for dealing with external processes, fs i/o, and other local unix things. However, I noticed that tokio does not provide utility helpers on futures, like the `join!` and `select!` macros, or the many other useful concurrency primitives in `futures`, so I am using the `futures` lib for those.

(most of the non-networking stuff in `async-std` is labelled "unstable" in the docs and I am not writing a networking app, so I am not looking at it any more)

I just noticed the duplicate functionality and I wanted to ask, because the Rust async ecosystem is confusing me with all these libs, which all have the same goal of providing the foundations for async.

-------------------------

Background (if you have any advice, would be nice):

I am trying to convert some software I have (naively) written using OS threads, to use async/await instead. It is not a network app or a CPU hog, but a daemon running on my server to manage a local collection of files. It needs to spawn and monitor many external processes. All its threads mostly sit idly waiting on processes, fs i/o, or channels.

(speaking of which, does anyone know of an async-based equivalent to `notify` for watching for FS events?)

I am doing this because the current version spawns far too many threads (>1000) and I've had panics from reaching OS limits and from memory allocation failures with all the stacks for them.

I think it is easier and more elegant to use async/await for this, as the problem is naturally expressed in terms of concurrent tasks (hence why I ended up with so many threads), rather than trying to limit the amount of threads somehow, which would be uglier.

---

### Post 65
**r/rust** · score=35 · comments=4 · upvote_ratio=0.95 · age=119d · [permalink](https://reddit.com/r/rust/comments/1qp88he/hitbox_020_async_http_caching_framework_for_rust/)

**Hitbox 0.2.0 - Async HTTP caching framework for Rust with Tower middleware support**

Hi Rustaceans!

We're excited to announce **hitbox 0.2.0** \- a complete rewrite of our async caching framework, now with first-class Tower middleware support.

# What is Hitbox?

Hitbox brings declarative HTTP caching to Rust - for both servers and clients. Define what to cache, how to cache and how to generate keys - Hitbox handles the rest transparently through a type-safe state machine, keeping your code free of caching logic.

# What's New in 0.2.0

**Complete Architecture Rewrite:**

* Migrated from actix to Tower/tokio ecosystem
* Type-safe FSM for cache state transitions
* Modular design with separate crates for core, backends, and integrations

**Multiple Backend Support:**

* `hitbox-moka` \- High-performance in-memory cache with byte-based eviction
* `hitbox-redis` \- Redis backend with cluster support
* `hitbox-feoxdb` \- Embedded persistent cache with per-key TTL
* Composition backend - chain multiple backends (L1/L2 caching)

**HTTP Support (**`hitbox-http`**):**

* Cacheable HTTP request/response types
* Flexible predicates for request/response filtering (method, headers, status codes, body content)
* Pluggable key extractors (method, path, headers, query, body with jq expressions)

**Framework Integrations:**

* `hitbox-tower` \- Tower middleware for axum, hyper
* `hitbox-reqwest` \- Middleware for reqwest HTTP client

**Features:**

* Stale-while-revalidate with background refresh
* Dogpile/stampede prevention
* Configurable serialization (Bincode, rkyv, RON)
* Optional compression (gzip, zstd)
* Observability with metrics and tracing

# Quick Example (Axum)

    use std::time::Duration;
    
    use axum::{Router, routing::get};
    use hitbox::Config;
    use hitbox::Neutral;
    use hitbox::policy::PolicyConfig;
    use hitbox_http::extractors::Method as MethodExtractor;
    use hitbox_http::extractors::path::PathExtractor;
    use hitbox_http::predicates::request::Method;
    use hitbox_http::predicates::response::{StatusClass, StatusCodePredicate};
    use hitbox_moka::MokaBackend;
    use hitbox_tower::Cache;
    
    #[tokio::main]
    async fn main() {
        // Configure in-memory cache backend (100 MB limit)
        let backend = MokaBackend::builder()
            .max_bytes(100 * 1024 * 1024)
            .build();
    
        // Define caching policy
        let config = Config::builder()
            .request_predicate(Method::new(http::Method::GET).unwrap())
            .response_predicate(Neutral::new().status_code_class(StatusClass::Success))
            .extractor(MethodExtractor::new().path("/api/{resource}"))
            .policy(PolicyConfig::builder().ttl(Duration::from_secs(60)).build())
            .build();
    
        let app = Router::new()
            .route("/api/data", get(handler))
            .layer(Cache::builder().backend(backend).config(config).build());
    
        let listener = tokio::net::TcpListener::bind("0.0.0.0:3000").await.unwrap();
        axum::serve(listener, app).await.unwrap();
    }
    
    async fn handler() -> &'static str {
        "Hello, cached world!"
    }

# Links

* [GitHub](https://github.com/hit-box/hitbox)
* [Documentation](https://docs.rs/hitbox)
* [Examples](https://github.com/hit-box/hitbox/tree/main/examples/examples)

What caching patterns do you use in your projects? We'd love to hear what features would be most useful for your use cases!

---

### Post 66
**r/rust** · score=35 · comments=37 · upvote_ratio=0.84 · age=944d · [permalink](https://reddit.com/r/rust/comments/17h46nf/is_it_possible_to_avoid_async_runtime_in_a_rust/)

**Is it possible to avoid Async Runtime in a Rust project**

Hello *Rustaceans,*

I'm a beginner in Rust and have started exploring concurrency. I've come across the Async/Await paradigm and understand that for CPU-bound processes, cooperative scheduling, as used by async runtimes like Tokio, isn't ideal. However, I've noticed that many crates offer primarily async methods, which leads to a cascading effect of converting my code to async, even when I initially intended to use simple threads for my CPU-bound tasks.

My question is two-fold:

1. Are there medium to large-sized projects in Rust that are primarily developed without using Async/Await, relying instead on std::threads?
2. Given the prevalence of async methods in crates, is it fair to say that Tokio or similar async runtimes are becoming an implicit standard in Rust, regardless of whether the tasks are CPU-bound or I/O-bound?

&#x200B;

&#x200B;

---

### Post 67
**r/rust** · score=35 · comments=2 · upvote_ratio=0.94 · age=569d · [permalink](https://reddit.com/r/rust/comments/1gjm1dt/schemers_a_workinprogress_implementation_of_r6rs/)

**Scheme-rs: a work-in-progress implementation of R6RS scheme designed to fully leverage the async Rust ecosystem**

[Github link](https://github.com/maplant/scheme-rs)


A little over a year ago I started working on an interpreter for R6RS Scheme designed to fit nicely into async Rust projects, specifically ones that use Tokio (for now). It's largely incomplete and I haven't worked on it a while, but it feels novel enough that it felt like a shame to not release it or announce it anywhere. I'm sure I'll get back to finishing it eventually.


Basically, you can think of it as a version of Scheme that let's you use Tokio/async Rust features: spawn tasks, await futures, etc. Or, alternatively, you can think of it as a version of async Rust where all values are GC'd, all futures are shared, and the syntax is uh, Scheme.


Again, it's super incomplete. There's basically nothing there for actually getting work done. But the bones feel strong. Today I spent some time implementing async functions as Scheme builtins: \`await\`, \`sleep\`, \`spawn\` and \`join\` and it was incredibly painless. Also tail calls work fine.


Anyway, I hope someone finds this at least interesting, maybe as a starting off point for their own project.

---

### Post 68
**r/rust** · score=30 · comments=14 · upvote_ratio=0.86 · age=946d · [permalink](https://reddit.com/r/rust/comments/17f5qaa/anything_like_write_your_own_tokioasyncstd/)

**Anything like write your own tokio/async-std?**

Async rust is not the easiest to understand and understanding how tokio or other async related libraries work. Is there anything like write your own async runtime, executor. How to use futures library for writing your own simple tokio, tutorial, blog, talk anything like that.

Thank you

---

### Post 69
**r/rust_gamedev** · score=29 · comments=3 · upvote_ratio=1.00 · age=1716d · [permalink](https://reddit.com/r/rust_gamedev/comments/po8o06/websocket_physics_example_using_tokiotungstenite/)

**Websocket physics example using tokio-tungstenite and rapier.rs**

I've made a simple multiplayer physics playground using tokio-tungstenite and rapier. It uses protobufs for serialization. Also included lots of comments. 

The client just renders the incoming data without any prediction or interpolation. Even without any interpolation, it still runs smoothly.

[https://github.com/Descrout/rust-multiplayer-physics](https://github.com/Descrout/rust-multiplayer-physics)

&#x200B;

https://i.redd.it/a7a2tjbqhin71.gif

---

### Post 70
**r/rust_gamedev** · score=28 · comments=19 · upvote_ratio=0.94 · age=1846d · [permalink](https://reddit.com/r/rust_gamedev/comments/n6yw61/threads_or_tokio_for_networking/)

**Threads or Tokio for Networking?**

Hi!

I just started a new project and I'm unsure whether or not I should use Tokio for the game server or just use threads.

Personally, I find threads easier in Rust. In general I find threads easier to grasp than async / await but that's besides the point. Might as well get comfortable with it if that's the way.

So, for game server networking stuff, would you suggest threads or async? Is one obviously more performant (assuming that there's a fair amount of traffic in game servers. It's not like the connections are idle for a very long time)? I'm really not sure if I get any benefit out of tokio. I'm probably not doing many database requests. I'm probably not reading lots of files from the file system server side. Do I then get something out of it? 

Thanks.

---

### Post 71
**r/rust** · score=27 · comments=10 · upvote_ratio=0.90 · age=325d · [permalink](https://reddit.com/r/rust/comments/1lt3vyg/lfshardedringbuf_an_async_lockfree_sharded_ring/)

**lf-shardedringbuf - An Async, Lock-Free, Sharded Ring Buffer in Rust**

Hey there! 

I was working on my own implementation of an asynchronous ring buffer ([lf-shardedringbuf](https://github.com/asder8215/lf-shardedringbuf)) that can perform concurrent operations and approaches enqueuing and dequeuing in shards. It heavily relies on Tokio's [task\_local](https://docs.rs/tokio/latest/tokio/macro.task_local.html) variables to promote fairness and reduce contention on the shards that enquerer tasks and dequerer tasks operate on. Moreover, I have specific shard policies laid out (i.e., Sweep or ShiftBy) that could benefit someone working in a SPSC, MPSC, or MPMC environment.

I still have to perform rigorous testing on this data structure and ensure that everything works correctly (plus documentation!), but I was hoping to hear any feedback or the sorts on what I have here. I'm also relatively new to working in Rust (having only a few side projects on my name) and working on open source projects, so if there is anything that I am doing awkwardly or areas that I should improve on, I am open to suggestions.

Here are the links to my repo/crates.io:

* Repo: [https://github.com/asder8215/lf-shardedringbuf](https://github.com/asder8215/lf-shardedringbuf)
* Crates.io: https://crates.io/crates/lf-shardedringbuf

---

### Post 72
**r/rust** · score=27 · comments=3 · upvote_ratio=0.97 · age=662d · [permalink](https://reddit.com/r/rust/comments/1eizpss/async_raft_implementation_in_rust_lang/)

**Async Raft implementation in Rust lang**

note - I am a solo-dev.

It has some optimizations like -

* runtime cluster membership (makes it more scalable)
* default leader
* leader preference
* It does not assumes storage to be non-malicious. It can repair its storage. (inspired from tigerbeetledb)
* It doesn't use any serialisation library, it works on bytes directly.
* zero-copy support.
* log compaction, etc.

It is built on tokio-rs.

please take a look and help me make it better [https://github.com/spacewalkhq/raft-rs](https://github.com/spacewalkhq/raft-rs)

---

### Post 73
**r/learnrust** · score=27 · comments=11 · upvote_ratio=0.97 · age=1842d · [permalink](https://reddit.com/r/learnrust/comments/na7c3o/my_first_rust_app/)

**My first Rust app**

Hello everyone,

today I released the alpha version of my first Rust project. It's a plugin manager for the MMORPG Lord of the Rings Online. You can install, delete and download plugins with it.

[https://github.com/mawilms/lembas](https://github.com/mawilms/lembas)

The code is still very rough and definitely needs an overhaul. I use iced for the GUI and tokio for async stuff like the plugin downloading.

I appreciate every tip or critic regarding my actual code. I already have a list with things I want to change. This is my list so far:

\- Implement proper tests (How would you test the network communciation and the overall installation process?)

\- Decouple the messy Plugin and PluginRow structure. This structure can be found [here](https://github.com/mawilms/lembas/blob/main/src/core/plugin.rs) and [here](https://github.com/mawilms/lembas/blob/main/src/gui/views/plugins.rs#L216). The problem got worse and worse the bigger the app became. The initial idea was to separate the inner plugin logic from the Plugin representation in the GUI. Maybe someone has an idea how to do it better :>

\- The caching logic is currently messy. I currently check how to handle the syncro between the API and the local database better.

\- The actual [installer](https://github.com/mawilms/lembas/blob/main/src/core/installer.rs) became a mess of different Path creations. I'm sure this can be handled better.

If you find something else pls contact me.

Thanks for taking your time and giving me feedback!

---

### Post 74
**r/rust** · score=26 · comments=44 · upvote_ratio=0.81 · age=1049d · [permalink](https://reddit.com/r/rust/comments/14ykj8z/how_much_of_a_reason_do_you_have_to_give_the/)

**How much of a reason do you have to give the async rust app more than 1 CPU in k8s**

So basically the question in the header.   
But more detailed: "Why bother spawning an event loop per thread(which is what multi-threaded runtimes are) if you can just spawn more pods with a single CPU and one event loop? Assuming you have no CPU-intensive tasks. But even if you have - what's the difference between blocking one event loop in a thread/core or one event loop in a pod with a single core."  
Context: NodeJs. You have no reason to give your node app more than 1 cpu. Making a cluster of nodejs processes which is what some people do has no reason either when you are inside the k8s since you can just spawn more pods with cpu:1  


[Asked](https://www.reddit.com/r/scala/comments/14qjty9/how_much_reason_is_there_to_be_multithreaded_in/) a similar question on scala sub since tokio and cats-effect do very similar things but no real answer except that a lot of scala/java libraries do need blocking threads and if you want to use those you better have ~~all the cores~~ more than 1 core

---

### Post 75
**r/rust** · score=26 · comments=12 · upvote_ratio=0.88 · age=1287d · [permalink](https://reddit.com/r/rust/comments/yy3ch6/building_robust_server_with_async_rust_and_tokio/)

**Building Robust Server with Async Rust and Tokio**

(no body — link/image post)

---

### Post 76
**r/rust_gamedev** · score=26 · comments=0 · upvote_ratio=0.96 · age=390d · [permalink](https://reddit.com/r/rust_gamedev/comments/1kd0k99/gamedev_log_geological_climate_world_generation/)

**[GameDev log] Geological & Climate World Generation Update + Async Loading Question**

Hello there!  
  
Three months ago, I shared a post about my procedural world generation system, which simulates plate tectonics, wind, temperature, precipitation, and more:  
[https://www.reddit.com/r/rust\_gamedev/comments/1ilcngq/mapgeneration\_with\_geological\_and\_climate/](vscode-file://vscode-app/usr/share/code/resources/app/out/vs/code/electron-sandbox/workbench/workbench.html)

Since then, I’ve made a lot of progress! Here’s what’s new:

# 🌍 What’s New?

* **Minimap Overhaul:** Each hex is colored by biome or faction, making it (much?) easier to read at a glance.
   * And no, Im not that proficient in Blender. But Rome was not build in a day! So all you get in terms of images today is the minimap projections.
* **World Generation Improvements:**
   * Deeper tectonic simulations, including all of these interaction types: [https://en.wikipedia.org/wiki/List\_of\_tectonic\_plate\_interactions](https://en.wikipedia.org/wiki/List_of_tectonic_plate_interactions)
   * Better biome transitions and more natural coastlines.
   * Improved river and lake placement.
   * More robust climate simulation, including precipitation and erosion.
   * Faction placement logic is now more balanced and (almost) visually clear on the minimap.
* **Codebase Refactoring:**
   * Modularized world generation.
   * Easier to tweak parameters for map size, climate, and plate tectonics in the "new game menu".

# 🕹️ Main Mechanics & Inspirations

At its core, the game is a 4X strategy (Explore, Expand, Exploit, Exterminate), but with a twist:  
I want it to be a pick-and-mix of my favorite mechanics from games like Civilization, Stellaris, Europa Universalis, Victoria, and Total War.

* Explore: Uncover a procedurally generated world shaped by geology and climate.
* Expand: Settle, claim, and develop new lands, adapting to different biomes and climates.
* Exploit: Manage resources, trade, and magical elements unique to your faction and environment.
* Exterminate: Engage in diplomacy, war, and intrigue—each faction’s strengths and magic shape their approach.

The goal is to blend deep simulation, replayable worldgen, and creative faction variety for emergent stories and strategy. And yes, I do enjoy map-painting games (disguised spreadsheets).

# 🌱 Factions: Sentient Plant Civilizations

Factions in my game are high-fantasy, sentient plant societies. Each faction is defined by several key dimensions:

* **Preferred Biome:** Each faction thrives best in a specific biome, inspired by real-world climate bands. Biomes include Arctic, Boreal, Grassland, Forest, Marshland, Desert, Savanna, and Rainforest. These are mapped along axes like wet–dry and cold–hot, similar to how Stellaris handles habitability.
* **Species Group:** Factions are built around creative plant species such as Treefolk, Shroomfolk, Flowerfolk, Succulents, Fruitfolk, and Grassfolk. Each species brings unique traits and cultural flavor—think along the lines of Warhammer’s diverse races.
* **Primary & Secondary Focus:** These determine a faction’s strengths and playstyle, with combinations like Martial, Mystical, Industrial, Scientific, Commercial, and Agricultural. This system is inspired by the flexible approaches in Civ, Humankind, and Stellaris.
* **Magical Element:** Every faction is attuned to a magical element—Water, Fire, Earth, or Air—which shapes their abilities and environmental interactions (think Avatar: The Last Airbender).
* **Background:** Each faction has a unique lore blurb and emblem, further distinguishing their identity.

# 🚧 What’s Next?

**1. Async World Generation & Loading Screen**

One thing I’m struggling with is making world generation asynchronous, so I can display a loading screen with a progress bar while the world is being built.  
Right now, everything runs on the main thread, so the game just freezes until the map is ready.

* Has anyone implemented async tasks in Bevy?
* How do you track and report progress from a background task to the UI?
* Any tips or patterns for integrating this with Bevy’s ECS and resource system?

**2. Circumnavigable world**

Modify the world generation so that right and left sides match up, so that  we may go round and round and round and round.

**3. 3d models version 2**

I'm also gonna put some work into the 3d models, and get a better hang of blender. So next time, maybe I can show some models! Version 1 of my 3d models are horendus..

# 💬 Feedback & Questions

* Any suggestions for further improving the realism of archipelagos, volcanic hotspots, or biome transitions?
* Tips for async loading and progress tracking in Bevy?
* I’d love to hear your ideas for interesting factions! What kinds of civilizations, cultures, or species would you like to see in a world shaped by geology and climate? Please drop your suggestions in the comments below!
* General feedback is also welcome!

Thanks for reading! Looking forward to your thoughts and advice.  
  
🖼️ Images:  
1. Map Size: 6 (224x112), Major Plates: 7, Minor Plates: 9, 24 factions  
2. Map Size: 4 (160x80), Major Plates: 7, Minor Plates: 9, 16 factions  
3. Map Size: 4 (160x80), Major Plates: 5, Minor Plates: 7, 16 factions  
4. Map Size: 2 (96x48), Major Plates: 5, Minor Plates: 7, 8 factions

# 

---

### Post 77
**r/learnrust** · score=25 · comments=1 · upvote_ratio=1.00 · age=66d · [permalink](https://reddit.com/r/learnrust/comments/1s0xetr/i_built_a_collection_of_miniassignments_for/)

**I built a collection of mini-assignments for learning Tokio and async Rust**

I've been deep-diving into the Tokio runtime, and to help solidify what I've learned, I started building a series of "mini-assignments."

These are small, practical projects designed to be well-defined and contained within a single file - perfect for anyone who prefers learning by doing over just reading docs.

I've completed four assignments so far and am currently working on the fifth. Each one focuses on a different core concept:

- Concurrent Web Fetcher
- Rate-Limited Task Queue
- Chat Server
- Graceful Shutdown

**An example assignment:**

```text
// Assignment 1: Concurrent Web Fetcher
//
// Objective: Build a CLI tool that fetches multiple URLs concurrently and
// reports results.
//
// Requirements:
//
//  1. Accept a hardcoded list of at least 5 URLs (or take them from
//     command-line args - your choice)
//  2. Fetch all URLs concurrently using tokio::spawn and reqwest
//  3. For each URL, print:
//      - The URL
//      - The HTTP status code (or the error if the request failed)
//      - How long that individual request took
//  4. After all requests complete, print the total elapsed time
//  5. Handle errors gracefully — a single failed URL should not crash the
//     program
//
// Hints:
//
//  - You'll need to add tokio (with full features) and reqwest to your
//    Cargo.toml
//  - std::time::Instant is fine for timing
//  - Think about what type JoinHandle returns and how to collect results
//
// Grading criteria:
//
//  - All URLs fetched concurrently (not sequentially!)
//  - Errors are handled, not unwrap()'d
//  - Clean, idiomatic code
```

I'm sharing the repo for anyone else looking for a structured way to learn async Rust. If you have suggestions for other "assignments" that would be good for intermediate learners, feel free to share.

---

### Post 78
**r/learnrust** · score=25 · comments=14 · upvote_ratio=0.92 · age=2122d · [permalink](https://reddit.com/r/learnrust/comments/i3glax/rust_equivalent_of_jss_promiseall/)

**Rust equivalent of JS's Promise.all**

Hello,

I come from Node world and I am slowly trying to get  into rust and it's async  and I am still a little bit lost.

Currently I am trying to implement something, which in JS is known as Promise.all [https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global\_Objects/Promise/all](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise/all)

Promise.all is actually a promise that takes an array of promises as an input (an iterable). Then it gets resolved when all the promises get resolved or any one of them gets rejected.

for example:

```
const getUser = (id) => new Promise((resolve) => setTimeout(() => resolve({id}), 200));

const specificIds = [1, 2, 3, 4, 5, 6];
const loop = async () => {
    const users = [];
    for (let i = 0; i < specificIds.length; i++) {
        const user = await getUser(i);
        users.push(user);
    }
    console.log('loop done');
};

const all = async () => {
    const promises = specificIds.map((id) => getUser(id));
    const users = await Promise.all(promises);
    console.log('.all done');
};

loop();
all();
```

thanks to Promise.all execution of 'all' is waaay faster than awaiting multiple times.

I am wondering how can I achieve same functionality using rust's async? Should I use tokio for that, or rust has some build in feature which allows me to execute those async task in parallel?

---

### Post 79
**r/rust** · score=24 · comments=26 · upvote_ratio=0.76 · age=825d · [permalink](https://reddit.com/r/rust/comments/1ax5038/what_is_the_performance_cost_of_running_rust/)

**what is the performance cost of running rust programs with a runtime for async in the binary? (tokio, smol async-std etc.)**

>more specifically -- on principle and in particular implementations -- are these runtimes "lazy" or "zero cost" etc in some sense? no cost if no async calls actually used and awaited? or is there always necessarily a runtime overhead in having such a runtime in there?



---

### Post 80
**r/rust** · score=23 · comments=13 · upvote_ratio=0.63 · age=264d · [permalink](https://reddit.com/r/rust/comments/1n9ctc3/we_built_an_opensource_s3native_sql_query/)

**We built an open-source, S3-native SQL query executor in Rust. Here's a deep dive into our async architecture.**

Hey r/rust,

I'm the co-founder of Databend, an open-source Snowflake alternative written in Rust. I wanted to share a technical deep-dive into the architecture of our query executor. We built it from the ground up to tackle the unique challenges of running complex analytical queries on high-latency object storage like S3. Rust's powerful abstractions and performance were not just helpful—they were enabling.

# The Problem: High-Latency I/O vs. CPU Utilization

A single S3 `GET` request can take 50-200ms. In that time, a modern CPU can execute **hundreds of millions of instructions**. A traditional database architecture would spend >99% of its time blocked on I/O, wasting the compute you're paying for.

We needed an architecture that could:

* Keep all CPU cores busy while waiting for S3.
* Handle CPU-intensive operations (decompression, aggregation) without blocking I/O.
* Maintain backpressure without complex locking.
* Scale from single-node to distributed execution seamlessly.

# The Architecture: Event-Driven Processors

At the heart of our executor is a state machine where each query operator (a `Processor`) reports its state through an `Event` enum. This tells the scheduler exactly what kind of work it's ready to do.

    #[derive(Debug)]
    pub enum Event {
        NeedData,     // "I need input from upstream"
        NeedConsume,  // "My output buffer is full, downstream must consume"
        Sync,         // "I have CPU work to do"
        Async,        // "I'm starting an I/O operation"
        Finished,     // "I'm done"
    }
    
    #[async_trait::async_trait]
    pub trait Processor: Send {
        fn name(&self) -> String;
        
        // Report current state to scheduler
        fn event(&mut self) -> Result<Event>;
        
        // Synchronous CPU-bound work
        fn process(&mut self) -> Result<()>;
        
        // Asynchronous I/O-bound work
        #[async_backtrace::framed]
        async fn async_process(&mut self) -> Result<()>;
    }

But here's where it gets interesting. To allow multiple threads to work on the query pipeline, we need to share `Processor`s. We use `UnsafeCell` to enable interior mutability, but wrap it in a safe, atomic-ref-counted pointer, `ProcessorPtr`.

    // A wrapper to make the Processor Sync
    struct UnsafeSyncCelledProcessor(UnsafeCell<Box<dyn Processor>>);
    unsafe impl Sync for UnsafeSyncCelledProcessor {}
    
    // An atomically reference-counted pointer to our processor.
    #[derive(Clone)]
    pub struct ProcessorPtr {
        id: Arc<UnsafeCell<NodeIndex>>,
        inner: Arc<UnsafeSyncCelledProcessor>,
    }
    
    impl ProcessorPtr {
        /// # Safety
        /// This method is unsafe because it directly accesses the UnsafeCell.
        /// The caller must ensure that no other threads are mutating the processor
        /// at the same time. Our scheduler guarantees this.
        pub unsafe fn async_process(&self) -> BoxFuture<'static, Result<()>> {
            let task = (*self.inner.get()).async_process();
            
            // Critical: We clone the Arc to keep the Processor alive
            // during async execution, preventing use-after-free.
            let inner = self.inner.clone();
            
            async move {
                let res = task.await;
                drop(inner); // Explicitly drop after task completes
                res
            }.boxed()
        }
    }

# Separating CPU and I/O Work: The Key Insight

The magic happens in how we handle different types of work. We use an enum to explicitly separate task types and send them to different schedulers.

    pub enum ExecutorTask {
        None,
        Sync(ProcessorWrapper),          // CPU-bound work
        Async(ProcessorWrapper),         // I/O-bound work
        AsyncCompleted(CompletedAsyncTask), // Completed async work
    }
    
    impl ExecutorWorkerContext {
        /// # Safety
        /// The caller must ensure that the processor is in a valid state to be executed.
        pub unsafe fn execute_task(&mut self) -> Result<Option<()>> {
            match std::mem::replace(&mut self.task, ExecutorTask::None) {
                ExecutorTask::Sync(processor) => {
                    // Execute directly on the current CPU worker thread.
                    self.execute_sync_task(processor)
                }
                ExecutorTask::Async(processor) => {
                    // Submit to the global I/O runtime. NEVER blocks the current thread.
                    self.execute_async_task(processor)
                }
                ExecutorTask::AsyncCompleted(task) => {
                    // An I/O task finished. Process its result on a CPU thread.
                    self.process_async_completed(task)
                }
                ExecutorTask::None => unreachable!(),
            }
        }
    }

CPU-bound tasks run on a fixed pool of worker threads. I/O-bound tasks are spawned onto a dedicated `tokio` runtime (`GlobalIORuntime`). This strict separation is the most important lesson we learned: **never mix CPU-bound and I/O-bound work on the same runtime.**

# Async Task Lifecycle Management

To make our async tasks more robust, we wrap them in a custom `Future` that handles timeouts, profiling, and proper cleanup.

    pub struct ProcessorAsyncTask {
        // ... fields for profiling, queueing, etc.
        inner: BoxFuture<'static, Result<()>>,
    }
    
    impl Future for ProcessorAsyncTask {
        type Output = ();
        
        fn poll(mut self: Pin<&mut Self>, cx: &mut Context<'_>) -> Poll<Self::Output> {
            // ... record wait time for profiling
            
            // Poll the inner future, catching any panics.
            let poll_res = catch_unwind(move || self.inner.as_mut().poll(cx));
            
            // ... record CPU time for profiling
            
            match poll_res {
                Ok(Poll::Ready(res)) => {
                    // I/O is done. Report completion back to the CPU threads.
                    self.queue.completed_async_task(res);
                    Poll::Ready(())
                }
                Err(cause) => {
                    // Handle panics gracefully.
                    self.queue.completed_async_task(Err(ErrorCode::from(cause)));
                    Poll::Ready(())
                }
                Ok(Poll::Pending) => Poll::Pending,
            }
        }
    }

# Why This Architecture Works

1. **Zero Blocking**: CPU threads never wait for I/O; the I/O runtime never runs heavy CPU work.
2. **Automatic Backpressure**: The `Event::NeedConsume` state naturally propagates pressure up the query plan.
3. **Fair Scheduling**: We use a work-stealing scheduler with time slices to prevent any single part of the query from starving others.
4. **Graceful Degradation**: Slow I/O tasks are detected and logged, and panics within a processor are isolated and don't bring down the whole query.

This architecture allows us to achieve >90% CPU utilization even with S3's high latency and scale complex queries across dozens of cores.

# Why Rust Was a Great Fit

* **Fearless Concurrency:** The borrow checker and type system saved us from countless data races, especially when dealing with `UnsafeCell` and manual memory management for performance.
* **Zero-Cost Abstractions:** `async`/`await` allowed us to write complex, stateful logic that compiles down to efficient state machines, without the overhead of green threads.
* **Performance:** The ability to get down to the metal with tools like `std::sync::atomic` and control memory layout was essential for optimizing the hot paths in our executor.

This was a deep dive, but I'm happy to answer questions on any part of the system. What async patterns have you found useful for mixing CPU and I/O work?

If you're interested, you can find the full source code and blog below.

Code: [https://github.com/databendlabs/databend](https://github.com/databendlabs/databend) 

Blog: [https://www.databend.com/blog/engineering/rust-for-big-data-how-we-built-a-cloud-native-mpp-query-executor-on-s3-from-scratch/](https://www.databend.com/blog/engineering/rust-for-big-data-how-we-built-a-cloud-native-mpp-query-executor-on-s3-from-scratch/)

---

### Post 81
**r/rust** · score=23 · comments=30 · upvote_ratio=0.86 · age=816d · [permalink](https://reddit.com/r/rust/comments/1b54d4w/new_to_rust_questions_about_async/)

**New to Rust, questions about async**

Hey everyone, I’ve been spending the better part of two weeks learning Rust and I’m planning on creating a dedicated game server with Rust. I come from a background in JavaScript which is definitely on the other end of the spectrum but having memory management and so many different types has been a joy to work with. Borrowing system is brilliant and I’m enjoying my experience with Rust

However, searching the subreddit I see a lot of negativity surrounding async and I’m curious what y’all think I should do regarding my project. 

For my project I plan on using a tcp listening server and having a max player count per server of 250-500 players. It’s a 2D Tile based open World Game with turn based combat so no need for physics or things of that nature. 

I have looked into tokio but unsure if I should use it or the async standard library. I feel like async is the right direction considering the number of concurrent connections. 

---

### Post 82
**r/learnrust** · score=23 · comments=29 · upvote_ratio=0.76 · age=699d · [permalink](https://reddit.com/r/learnrust/comments/1dpv6wx/just_slap_arcmutext_on_everything/)

**Just slap Arc<Mutex<T>> on everyThing**

I set out over a year ago to learn asynchronous Python as a novel programmer. Saw Python jank and I knew there had to be a better way.

Six months ago I gave up the slippery snake and embraced the crab after seeing Rust top the dev roundups each year. A low level, strongly typed language, with intense rules peaked my interest.

I am now in race with my self and the compiler, reading all that I can about how to compose the ‘Blazingly Fast’ programs that I desire.

Finally I can stutter through the language and mostly understand the locals. Time to learn async. It is apparent that tokio is the way.

This lead to the pit of despair where I for the last three months have been wholly unprepared, under skilled and absolutly frustrated trying my hardest to learn lifetimes and asynchrony. 

Within the current skill gap I wasted so much time being unable to iterate. This has lead me to read thousands of pages on the docs and hundreds of hours of video. What I learned was shocking.

If you are in doubt, slap Arc::new(Mutex::new(that_bitch)) and move on.

The pit of despair had led me to grow immensely as a rust developer. 

The pit of despair had stunted my growth as a programmer entirely. I had not committed a single thing to my body of work while fixating on this issue. 

I hope as the skill gap narrows I’ll be willing to be curt with lifetimes but as of now I will pass.

All of this suffering is likely caused by me being self taught and wanting to learn like a toddler tasting everything at knee level.

But today I finally spawned a thread, started a loop and inside of had two way communication. The level of relief I feel is incredible. Catharsis.

---

### Post 83
**r/rust** · score=22 · comments=6 · upvote_ratio=0.73 · age=371d · [permalink](https://reddit.com/r/rust/comments/1krywci/mastering_tokio_streams_a_guide_to_asynchronous/)

**Mastering Tokio Streams: A Guide to Asynchronous Sequences in Rust**

Asynchronous programming has revolutionized how we build scalable, high-performance systems, especially in the realm of backend development where handling dynamic, time-sensitive data is a daily challenge. Rust, with its focus on safety and efficiency, has embraced this paradigm through its async/await syntax, and **Tokio**, the leading async runtime, provides the tools to make it shine. Among Tokio’s powerful abstractions, **streams** stand out as a key mechanism for processing asynchronous sequences of data — think real-time network packets, log entries, or event streams.

[https://medium.com/@Murtza/mastering-tokio-streams-a-comprehensive-guide-to-asynchronous-sequences-in-rust-3835d517a64e](https://medium.com/@Murtza/mastering-tokio-streams-a-comprehensive-guide-to-asynchronous-sequences-in-rust-3835d517a64e)

---

### Post 84
**r/rust_gamedev** · score=21 · comments=7 · upvote_ratio=1.00 · age=1608d · [permalink](https://reddit.com/r/rust_gamedev/comments/rsue3p/what_websocket_crate_to_use_with_macroquad_tokio/)

**What websocket crate to use with Macroquad? Tokio is incompatible**

***Solved***: I ended up going with the original `tungstenite` crate. Configuring the TCP socket to be non-blocking helps the Macroquad game run smoothly.

On my server, I used Tokio for websockets. I tried implementing it on my Macroquad game client as well, but I have discovered that they are [incompatible](https://github.com/not-fl3/macroquad/issues/182) because Tokio is a multi-threaded runtime, while Macroquad is single-threaded so that it can work with WASM. There are some workarounds provided at the link, but I would prefer to use another capable websockets crate if possible.

There is a chart of [rust websocket crates](https://github.com/flosse/rust-web-framework-comparison#websocket-libraries), but I am not sure how to determine which ones would be compatible with macroquad.

Which WebSockets crate is best to use with Macroquad?

***Edit***: Just discovered `web-sys` in Rust’s `wasm-bindgen` crate. It seems like it could work well with Macroquad but I have not tried implementing it yet.

---

### Post 85
**r/rust** · score=20 · comments=3 · upvote_ratio=0.82 · age=91d · [permalink](https://reddit.com/r/rust/comments/1rel4f8/i_built_a_modular_async_transactional_outbox_for/)

**I built a modular async Transactional Outbox for Rust — feedback welcome!**

Hi r/rust!

I've been working on microservices in Rust for a while, and one pain point kept coming up: the classic dual-write problem when you need to save something to the DB and publish an event (to Kafka, NATS, RabbitMQ etc.) atomically.

In other languages there are established solutions (Debezium, gruelbox/transaction-outbox etc.), but in Rust I couldn't find anything modular, async-native and easy to plug into sqlx/tokio-based services. So I decided to build my own small family of crates: **oxide-outbox**.

Main ideas behind it:

* Core crate (`outbox-core`) is storage-agnostic — just defines the Outbox trait and polling/publishing logic.
* Separate impls: `outbox-postgres` (using sqlx) for the outbox table, `outbox-redis` for deduplication/idempotency (via moka cache or redis itself).
* Fully async, tokio-based, no blocking.
* Simple polling worker.
* Focus on at-least-once + idempotency on consumer side.

It's still early (0.2.x), downloads are low, but it already works in my pet projects.

What's cooking right now: a `DlqProcessor` with two strategies (Single message / Batching):  
\- It listens to an `mpsc::Receiver`  
\- Tracks failure count per event in a fail-log  
\- Once retries exceed the configured threshold → moves the event from main outbox table to a dedicated DLQ table (separate storage)  
\- This way you can inspect/replay/analyze poisoned messages without polluting the main flow

Repo: [https://github.com/Vancoola/oxide-outbox](https://github.com/Vancoola/oxide-outbox)    
Crates: [https://crates.io/crates/outbox-core](https://crates.io/crates/outbox-core) (and outbox-postgres, outbox-redis)

I'd really appreciate thoughts from folks who deal with this in Rust:  
\- How do you handle failures/retries/DLQ in your outbox setups today?  
\- Any must-have features for prod? (tracing/metrics, more storages, exactly-once helpers, etc.)  
\- Design feedback welcome too!

  
Thanks for reading — open to issues, or PRs. 🦀

---

### Post 86
**r/rust** · score=19 · comments=4 · upvote_ratio=0.83 · age=187d · [permalink](https://reddit.com/r/rust/comments/1p3e8or/fracture_deterministic_chaos_testing_for_async/)

**fracture - Deterministic chaos testing for async Rust and is a drop-in for Tokio**

# Fracture

>⚠️ **PROJECT IS IN ALPHA** \- Fracture is in early development (v0.1.0). The core concepts work, but there are likely edge cases and bugs we haven't found yet. **Please report any issues you encounter!** The irony is not lost on us that a chaos testing tool needs help finding its own bugs. 🙃

**Deterministic chaos testing for async Rust. Drop-in for Tokio.**

Fracture is a testing framework that helps you find bugs in async code by simulating failures, network issues, and race conditions—all deterministically and reproducibly. Note that Fracture is only a drop-in replacement for Tokio and does not work with any other async runtime.

# The Problem

Most async Rust code looks fine in tests but breaks in production:

    async fn handle_request(db: &Database, api: &ExternalApi) -> Result<Response> {
        let user = db.get_user(user_id).await?;  // What if the DB times out?
        let data = api.fetch_data().await?;       // What if the API returns 500?
        Ok(process(user, data))
    }

**Your tests pass because they assume the happy path.** Production doesn't.

# The Solution

Fracture runs your async code in a **simulated environment** with **deterministic chaos injection**:

    #[fracture::test]
    async fn test_with_chaos() {
        // Inject 30% network failure rate
        chaos::inject(ChaosOperation::TcpWrite, 0.3);
        
        // Your code runs with failures injected
        let result = handle_request(&db, &api).await;
        
        // Did your retry logic work? Did you handle timeouts?
        assert!(result.is_ok());
    }

**Same seed = same failures = reproducible bugs.**

# Features

* ✅ **Deterministic** \- Control randomness with seeds, reproduce bugs every time
* ✅ **Fast** \- Pure in-memory simulation, no real network/filesystem
* ✅ **Chaos Injection** \- Network failures, delays, partitions, timeouts, task aborts
* ✅ **Drop-in Testing** \- Works like `#[tokio::test]` but with superpowers
* ✅ **Async Primitives** \- Tasks, channels, timers, TCP, select!, timeouts
* ✅ **Scenario Builder** \- Script complex failure sequences (partitions, delays, healing)

# How It Works

1. **Simulation Runtime** \- Fracture provides a complete async runtime that runs entirely in-memory
2. **Deterministic Scheduling** \- Task execution order is controlled by a seeded RNG
3. **Chaos Injection** \- At key points (sends, receives, I/O), Fracture can inject failures
4. **Time Control** \- Virtual time advances deterministically, no real sleeps
5. **Reproducibility** \- Same seed → same task order → same failures → same bugs

This is inspired by FoundationDB's approach to testing: run thousands of simulated scenarios to find rare edge cases.

---

### Post 87
**r/rust** · score=19 · comments=10 · upvote_ratio=0.91 · age=393d · [permalink](https://reddit.com/r/rust/comments/1kau73s/show_rrust_traceback_a_vs_code_extension_to_debug/)

**Show r/rust: TraceBack - A VS Code extension to debug async Rust tracing logs (v0.5.x)**

**TLDR**: We are releasing a new version of TraceBack (`v0.5.x`) - a VS Code extension to debug async Rust `tracing` logs in your editor.

**History**: Two weeks ago, you kindly gave us generous feedback on our first prototype (`v0.4.x`) \[1\]. We learnt a ton, thank you!

Here are some insights we took away from the discussions:

1. `tracing` \[2\] is very popular, but browsing "nested spans" in the Terminal is cumbersome.
2. debugging asynchronous Tokio threads is a pain \[2\]\[3\], particularly when using logs to do so.

**What's next?** We heard your feedback and are releasing a new prototype (`v0.5.x`).

In this release, we decided to:

1. add a "span navigator" to help browse nested spans and associated logs in your editor.
2. tightly integrate with the `tracing` library \[2\] to give Rust-projects that use `tracing` a first-class developer experience

[Demo](https://preview.redd.it/0gvz4hqdatxe1.png?width=2545&format=png&auto=webp&s=92973bfa136dff712052bef2ffed6054293a37dc)

🐞 It's still a prototype and probably buggy, but we'd love your feedback, particularly if you are a `tracing` user and regularly debug asynchronous Tokio threads 🦀

Github: [github.com/hyperdrive-eng/traceback](http://github.com/hyperdrive-eng/traceback)

\---

References:

\[1\]: [reddit.com/r/rust/comments/1k1dzw1/show\_rrust\_a\_vs\_code\_extension\_to\_visualise\_rust/](http://reddit.com/r/rust/comments/1k1dzw1/show_rrust_a_vs_code_extension_to_visualise_rust/)

\[2\]: [docs.rs/tracing/latest/tracing](http://docs.rs/tracing/latest/tracing)

\[3\]: "Is there any way to actually debug async Rust? \[...\] debugging any sort of async code (which is ALL code in a backend project), is an absolutely terrible experience" \~Source: [reddit.com/r/rust/comments/1dsynnr/is\_there\_any\_way\_to\_actually\_debug\_async\_rust](http://reddit.com/r/rust/comments/1dsynnr/is_there_any_way_to_actually_debug_async_rust)

\[4\]: "Why is async code in Rust considered especially hard compared to Go or just threads?" \~Source: [reddit.com/r/rust/comments/16kzqpi/why\_is\_async\_code\_in\_rust\_considered\_especially](http://reddit.com/r/rust/comments/16kzqpi/why_is_async_code_in_rust_considered_especially)

---

### Post 88
**r/rust** · score=18 · comments=11 · upvote_ratio=0.91 · age=118d · [permalink](https://reddit.com/r/rust/comments/1qq1xcz/struggling_to_reason_about_task_lifetimes_in/)

**Struggling to reason about task lifetimes in async Rust**

I’m running into a recurring issue in a long-lived async Rust service and I’m not satisfied with the explanations I’ve seen so far.

Context (simplified):

\- Tokio-based service

\- Thousands of concurrent tasks

\- Tasks spawn other tasks

\- Some tasks are expected to live “for the duration of the system”

\- Others should die deterministically on shutdown, timeout, or parent failure

The problem:

I can’t find a model that makes task lifetimes, cancellation, and ownership obvious and enforceable.

What I’ve tried:

	•Passing cancellation tokens everywhere (ends up leaky and informal)

	•Relying on drop semantics (works until it doesn’t)

	•“Structured concurrency”-inspired patterns (nice locally, messy globally)

What worries me:

	•Tasks that outlive their logical owner

	•Shutdown paths that depend on “best effort”

	•The fact that nothing in the type system tells me which tasks are allowed to live forever

So the question is very narrow:

How do you actually model task ownership and shutdown in large async Rust systems without relying on convention and discipline?

Not looking for libraries or blog posts.

I’m interested in models that survived production.

---

### Post 89
**r/rust_gamedev** · score=18 · comments=22 · upvote_ratio=1.00 · age=1482d · [permalink](https://reddit.com/r/rust_gamedev/comments/ujk2s6/choosing_a_networking_library_for_my_game/)

**Choosing a networking library for my game**

Hello,

I am currently developing a voxel based (raytraced) game in which the client is tightly coupled with the game server, even playing single player requires spinning up internal server (similar to minecraft).

For early development I just used TCP, but now I want to finally switch to UDP. I need to send unreliable packets (entity positions), big reliable packets (entity voxel data), reliable ordered packets (chat messages).

So far I found and checked out these libraries:

[enet](https://github.com/futile/enet-rs)  
- Golden standard, tested and reliable  
- Not native rust  
- Does not seem to be popular in rust

[turbulence](https://github.com/triplehex/turbulence)  
- Readme says it is not stable, but last meaningful commit was 1 year ago  
- Lacking documentation and examples  
- Not very popular

[laminar](https://github.com/TimonPost/laminar)  
- Last meaningful release was 3 years ago (ignoring changes that fix typos etc.)  
- Despite this, everywhere (book, readme) there are mentions that it is under "active development"  
- Created for Amethyst, which is dead. I am kinda fearful that the same thing will happen to this lib.

[Tachyon](https://github.com/gamemachine/tachyon-networking)  
- New and not tested in the battle  
- Many features that other libraries have planned, Tachyon actually has implemented  
- Lacking documentation (except for one big readme file), examples

[Quinn](https://github.com/quinn-rs/quinn)  
- Big, under active development (daily commits), very popular because web development.  
- Modular, ability to just use core implemetation: quinn-proto  
- Do i really need TLS certificates and cryptography for my playing with friends game server?  
- Stream based, I would need to implement recv/send messages on top of it (not that hard tbh)  
- Only reliable stream and "unreliable" messages.

In conclusion, the more I read the more I don't know :) Currently I am at the point of deciding to go minecraft way: Just use TCP and deal with the problems later, even though I know this is a bad idea.

---

### Post 90
**r/learnrust** · score=17 · comments=29 · upvote_ratio=0.79 · age=512d · [permalink](https://reddit.com/r/learnrust/comments/1hqs2w6/i_dont_get_the_point_of_asyncawait/)

**I don't get the point of async/await**

I am learning rust and i got to the chapter about fearless concurrency and async await.

To be fair i never really understood how async await worked in other languages (eg typescript), i just knew to add keywords where the compiler told me to.

I now want to understand why async await is needed.

What's the difference between:

```rust
fn expensive() {
    // expensive function that takes a super long time...
}

fn main() {
    println!("doing something super expensive");
    expensive();
    expensive();
    expensive();
    println!("done");
}
```

and this:

```rust
async fn expensive() {}

#[tokio::main]
async fn main() {
    println!("doing something super expensive");
    expensive().await;
    expensive().await;
    expensive().await;
    println!("done");
}
```


I understand that you can then do useful stuff with `tokio::join!` for example, but is that it? 
Why can't i just do that by spawning threads?

---

### Post 91
**r/learnrust** · score=17 · comments=7 · upvote_ratio=0.92 · age=2003d · [permalink](https://reddit.com/r/learnrust/comments/k4pfso/are_tokio_tasks_asynchronous/)

**Are tokio tasks asynchronous?**

I was reading about rust and concurrency.

Its written in almost every guide that an async function/block is not executed until awaited.

But, reading https://tokio.rs/tokio/tutorial/spawning#tasks it feels like spawning starts execution right away.
I feel like the .await on a task simply unwraps the result of the inside async task which was started at spawn time.

What am I missing here?

Thanks in advance.
> P.

---

### Post 92
**r/rust** · score=16 · comments=36 · upvote_ratio=0.92 · age=2648d · [permalink](https://reddit.com/r/rust/comments/ausuld/what_is_the_current_state_of_async_io_in_rust/)

**What is the current state of async IO in Rust?**

I’m asking about futures 0.3 and not 0.1

---

### Post 93
**r/learnrust** · score=16 · comments=6 · upvote_ratio=0.95 · age=1130d · [permalink](https://reddit.com/r/learnrust/comments/12wkd8o/what_is_everybody_using_as_an_inprocess_event/)

**What is everybody using as an in-process event system?**

I'm currently testing the waters to find out how much effort it is to throw together a small-ish, monolithic web application in Rust.

I can't seem to find an obvious, established solution for a simple in-process event dispatcher/event bus/pub-sub system or whatever you want to call it. :)

Example: If a new user signs-up to the website, I want to fire a "user.registered" event and have listeners in different modules do their domain-specific work. Some module could send a welcome e-mail to the new user, a project module could create a default project, a logging module would save the event & metadata in a datastore etc etc.

Since it's a monolithic application, it seems a bit overkill to use an external message queue like RabbitMQ for these events.

My day job is as a PHP backend developer and we have these all-encompassing web frameworks which usually come with a built-in event system for this, e.g. [Symfony's event dispatcher component](https://symfony.com/doc/current/components/event_dispatcher.html). With PHP being single-threaded, these events are handled synchronously within an HTTP request-response cycle. Whether it would be synchronous or async in Rust isn't all that important to me at the moment. My intention is mostly to avoid tight coupling between different domain-specific modules. If an expensive operation has to be performed, it can still be put onto RabbitMQ.

I'd be interested in hearing how other folks are solving this. Can't find anything in Zero2Prod, can't find anything on Are We Web Yet. Did find some crates, but nothing with a lot of downloads and most haven't been touched in a long while.

I'm thinking about rolling my own with a simple observer pattern implementation. Or perhaps it could be achieved with Tokio's [broadcast channels](https://tokio.rs/tokio/tutorial/channels#tokios-channel-primitives)?

---

### Post 94
**r/rust_gamedev** · score=16 · comments=16 · upvote_ratio=0.94 · age=549d · [permalink](https://reddit.com/r/rust_gamedev/comments/1gyr81e/wgpu_winit_030x_tokio/)

**WGPU + Winit 0.30.x + Tokio**

I recently wanted to learn wgpu and maybe implement some sprite batching with it. It seems like winit is the only viable option for windowing at the moment but I don't really see a good way to structure my project because of winit's new ApplicationHandler / callback based approach because of async. Do I really need to create some sort of polling thread to wait for the window to be created?

I'd prefer to keep tokio as my async runtime and not use pollster::on\_block which in my opinion defeats the entire purpose of async.

Have a Great Day!

---

### Post 95
**r/rust** · score=14 · comments=1 · upvote_ratio=0.94 · age=87d · [permalink](https://reddit.com/r/rust/comments/1ri8r06/project_update_webrtc_v0200alpha1_asyncfriendly/)

**[Project Update] webrtc v0.20.0-alpha.1 – Async-Friendly WebRTC Built on Sans-I/O, Runtime Agnostic (Tokio + smol)**

Hi everyone!

We're excited to share a major milestone for the webrtc-rs project: the first pre-release of **webrtc v0.20.0-alpha.1**. Full blog post here: [https://webrtc.rs/blog/2026/03/01/webrtc-v0.20.0-alpha.1-async-webrtc-on-sansio.html](https://webrtc.rs/blog/2026/03/01/webrtc-v0.20.0-alpha.1-async-webrtc-on-sansio.html)

In our previous updates, we announced:

* The \[Sans-I/O \`rtc\` crate reaching feature parity\]([https://www.reddit.com/r/rust/comments/1q3w7f1/project\_update\_announcing\_rtc\_030\_sansio\_webrtc/](https://www.reddit.com/r/rust/comments/1q3w7f1/project_update_announcing_rtc_030_sansio_webrtc/)) with the old async webrtc crate
* The \[v0.17.0 feature freeze\]([https://webrtc.rs/blog/2026/01/31/webrtc-v0.17.0-feature-freeze-sansio-shift.html](https://webrtc.rs/blog/2026/01/31/webrtc-v0.17.0-feature-freeze-sansio-shift.html)) and the shift toward a Sans-I/O architecture
* The \[architecture design\]([https://webrtc.rs/blog/2026/01/31/async-friendly-webrtc-architecture.html](https://webrtc.rs/blog/2026/01/31/async-friendly-webrtc-architecture.html)) for the new async-friendly webrtc crate

Today, that design is reality. **v0.20.0-alpha.1 is a ground-up rewrite** of the async \`webrtc\` crate, built as a thin layer on top of the battle-tested Sans-I/O \`rtc\` protocol core.

What's New?

* ✅ **Runtime Agnostic** – Supports Tokio (default) and smol via feature flags. Switching is a one-line Cargo.toml change; your application code stays identical.
* ✅ **Full Async API Parity** – Every Sans-I/O \`rtc\` operation has an \`async fn\` counterpart: \`create\_offer\`, \`create\_answer\`, \`set\_local\_description\`, \`add\_ice\_candidate\`, \`create\_data\_channel\`, \`add\_track\`, \`get\_stats\`, and more.
* ✅ **20 Working Examples** – All v0.17.x examples ported: data channels (6 variants), media playback/recording (VP8/VP9/H.264/H.265), simulcast, RTP forwarding, broadcast, ICE restart, insertable streams, and more.
* ✅ **No More Callback Hell** – The old v0.17.x API required \`Box::new(move |...| Box::pin(async move { ... }))\` with Arc cloning everywhere. The new API uses a clean trait-based event handler:

  

    ```rust
      #[derive(Clone)]
      struct MyHandler;
    
      #[async_trait::async_trait]
      impl PeerConnectionEventHandler for MyHandler {
          async fn on_connection_state_change(&self, state: RTCPeerConnectionState) {
              println!("State: {:?}", state);
          }
    
          async fn on_ice_candidate(&self, event: RTCPeerConnectionIceEvent) {
              // Send to remote peer via signaling
          }
    
          async fn on_data_channel(&self, dc: Arc<dyn DataChannel>) {
              while let Some(evt) = dc.poll().await {
                  match evt {
                      DataChannelEvent::OnOpen => println!("Opened!"),
                      DataChannelEvent::OnMessage(msg) => println!("Got: {:?}", msg),
                      _ => {}
                  }
              }
          }
      }
    
      let pc = PeerConnectionBuilder::new()
          .with_configuration(config)
          .with_handler(Arc::new(MyHandler))
          .with_udp_addrs(vec!["0.0.0.0:0"])
          .build()
          .await?;
      ```

No Arc explosion. No triple-nesting closures. No memory leaks from dangling callbacks.

Architecture

The crate follows a Quinn-inspired pattern:

* **\`rtc\` crate** (Sans-I/O) – Pure protocol logic: ICE, DTLS, SRTP, SCTP, RTP/RTCP. No async, no I/O, fully deterministic and testable.
* **\`webrtc\` crate** (async layer) – Thin wrapper with a \`Runtime\` trait abstracting spawning, UDP sockets, timers, channels, mutexes, and DNS resolution.
* **\`PeerConnectionDriver\`** – Background event loop bridging the Sans-I/O core and async runtime using \`futures::select!\` (not \`tokio::select!\`).

Runtime switching is just a feature flag:

    # Tokio (default)
    webrtc = "0.20.0-alpha.1"
    
    # smol
    webrtc = { version = "0.20.0-alpha.1", default-features = false, features = ["runtime-smol"] }

What's Next?

This is an alpha — here's what's on the roadmap:

* 🔄 **More Examples** – Adding parity with the full Sans-I/O \`rtc\` example set: ICE-TCP, mDNS, perfect negotiation, trickle ICE variants, RTCP processing, AV1 codec, stats, bidirectional simulcast.
* 🔄 **ICE Improvements** – IPv6 gather failures (\[#774\]([https://github.com/webrtc-rs/webrtc/issues/774](https://github.com/webrtc-rs/webrtc/issues/774))), graceful socket error recovery (\[#777\]([https://github.com/webrtc-rs/webrtc/issues/777](https://github.com/webrtc-rs/webrtc/issues/777))), localhost STUN timeout (\[#778\]([https://github.com/webrtc-rs/webrtc/issues/778](https://github.com/webrtc-rs/webrtc/issues/778))).
* 🔄 **H.265 Fixes** – Packetizer/depacketizer issues in simulcast and H.26x examples (\[#779\]([https://github.com/webrtc-rs/webrtc/issues/779](https://github.com/webrtc-rs/webrtc/issues/779))).
* 🔄 **Runtime Abstraction** – Introducing a \`RuntimeFactory\` trait so external crates can add runtime support (e.g., async-std, embassy) without forking.
* 🔄 **Performance & Testing** – Benchmarks, browser interop testing, deterministic test suites, memory leak verification.

Get Involved

This is the best time to shape the API — we'd love feedback:

* Try the alpha, run the examples, build something
* File issues for bugs and rough edges
* Contribute examples, runtime adapters, docs, or tests

Links:

* Blog Post: [https://webrtc.rs/blog/2026/03/01/webrtc-v0.20.0-alpha.1-async-webrtc-on-sansio.html](https://webrtc.rs/blog/2026/03/01/webrtc-v0.20.0-alpha.1-async-webrtc-on-sansio.html)
* Repo: [https://github.com/webrtc-rs/webrtc](https://github.com/webrtc-rs/webrtc)
* Examples: [https://github.com/webrtc-rs/webrtc/tree/master/examples](https://github.com/webrtc-rs/webrtc/tree/master/examples)
* Sans-I/O core: [https://github.com/webrtc-rs/rtc](https://github.com/webrtc-rs/rtc)
* Crate: [https://crates.io/crates/webrtc](https://crates.io/crates/webrtc)
* Docs: [https://docs.rs/webrtc](https://docs.rs/webrtc)
* Discord: [https://discord.gg/4Ju8UHdXMs](https://discord.gg/4Ju8UHdXMs)
* Main Project: [https://webrtc.rs/](https://webrtc.rs/)

Questions and feedback are very welcome!

---

### Post 96
**r/rust** · score=14 · comments=4 · upvote_ratio=0.83 · age=231d · [permalink](https://reddit.com/r/rust/comments/1o1ad7g/tokionetem_asyncread_asyncwrite_io_adapters_for/)

**tokio-netem – AsyncRead, AsyncWrite I/O adapters for chaos & network emulation**

🦀 Introducing [`tokio-netem`](https://github.com/brk0v/trixter/tree/main/tokio-netem) – network emulation building blocks for Async Rust.

Most tests assume a perfect network. **Production… doesn’t**.

Wrap any `AsyncRead`/`AsyncWrite` to simulate latency, jitter, bandwidth caps, corruption, abrupt closes, and more.

Examples:

 1. To emulate latency and delay writes:

```rust
let mut stream = TcpStream::connect("localhost:8080").await?;
let mut stream = stream.delay_writes(Duration::from_secs(1));
```

 2. To emulate abrupt terminations:

```rust
let (tx, rx) = oneshot::channel(); 
let stream = Shutdowner::new(stream, rx); 
tx.send(io::Error::other("abrupt 😢").into()).unwrap();
```

 3. To emulate data corruptions and test retry/fallback logic:

```rust
// inject data on read let (tx, rx) = mpsc::channel(1); 
let mut stream = ReadInjector::new(stream, rx); 
tx.send(Bytes::from_static(b"unexpected bytes")).await?;
```

… and more here:  [https://github.com/brk0v/trixter/tree/main/tokio-netem](https://github.com/brk0v/trixter/tree/main/tokio-netem)

---

### Post 97
**r/rust** · score=14 · comments=7 · upvote_ratio=0.82 · age=1002d · [permalink](https://reddit.com/r/rust/comments/164k4hf/ask_rrust_building_a_typosquatting_service_that/)

**Ask /r/rust: building a typosquatting service that scales using Tokio + Axum**

Hey folks, hope everyone's doing well. I'm reaching out here as a last resort in hopes to get some insight. 

## Context

I am currently working on a small little tool called [HaveIBeenSquatted](https://haveibeensquatted.com/) which will allow folks to type in a domain and from it, receive a quick report in realtime of all permutations of that domain and their status to detect [domain typosquatting](https://www.kaspersky.com/resource-center/definitions/what-is-typosquatting). 

## Technical background

The internal permutation/enrichment is powered by a small library I authored a while back, [twistrs](https://github.com/haveibeensquatted/twistrs). I'm using `axum` to spawn a websocket server which accepts a client connection in order to start generating the results and feeds them back as websocket responses.

### Implementation

#### Websocket connection handler

The internals of the websocket connection are trivial, we simply upgrade the connection and spawn the internal handler:

```rust
async fn squat_domain(
    Path(domain): Path<String>,
    ws: WebSocketUpgrade,
) -> Result<impl IntoResponse, ResponseError> {
    tracing::info!(
        "received domain squat request for {domain}",
        domain = domain
    );

    Ok(ws.on_upgrade(move |socket| async move {
        squat_domain_handler(socket, domain).await;
    }))
}
```

#### Domain squatting handler

The `squat_domain_handler` generates all possible domain permutations and starts resolving them. This happens in a `tokio::select!` with 5 match arms:

```rust
tokio::select! {
    _ = &mut connection_closed => {
			// Client closed connection
    },
    _ = interval.tick() => {
			// Check if the task queue is completed, if so
			// send a terminal message and return
    }
    e = event_rx.recv() => {
        if tx.send(Message::Text(serde_json::to_string(&e).unwrap())).await.is_err() {
            tracing::info!("client disconnected before we could send a response");
            break;
        }
    },
    resolved_domain = resolution_queue.join_next() => {
        let timeout = Duration::from_secs(15);

        if let Some(Ok(Some(domain))) = resolved_domain {
            async_enrichment_queue.spawn(join_all(vec![
                handle_dns_resolution(queue_size.clone(), domain.clone(), event_tx.clone()).boxed(),
                handle_http_banner(queue_size.clone(), domain.clone(), event_tx.clone()).boxed(),
                handle_whois(queue_size.clone(), domain.clone(), event_tx.clone()).boxed(),
            ]));
        }
    },
    async_enrichment_result = async_enrichment_queue.join_next() => {
        if let Some(Err(e)) = async_enrichment_result {
            tracing::error!("async enrichment task failed: {}", e);
        }
    },
}
```

## Challenges

In _general_ this works alright when running a squat request concurrently. However when running two or more, the entire runtime starts to grind to a halt. Results are extremely intermittent and most cases, especially when throttle to 0.5/1 CPU the entire core is remains stuck at ~99%.

## Question

* Is there a general pattern to adopt when handling websocket connections with "high" throughput?
* Are there any design patterns in terms of task scheduling one should consider when dealing with 100% network (I/O) bound tasks (i.e., HTTP request, DNS lookups, SMTP etc.)? 

> **Note** -- I even tried applying backpressure through a bounded channel to gradually chip away at the tasks however the issues still seemed to remain. 

Any help here would be greatly appreciated! More than happy to give more details to help drive the conversation.

---

### Post 98
**r/learnrust** · score=14 · comments=8 · upvote_ratio=0.95 · age=1010d · [permalink](https://reddit.com/r/learnrust/comments/15xcfdr/os_thread_scheduling_vs_tokio_runtime/)

**OS Thread Scheduling vs Tokio Runtime**

The OS normally schedules threads based on the progress they are making.  
For example, Rust will swap between my rust program and other machine tasks.  
So, similarly, if I understand, if a rust program spawns, say 10 threads on a machine with 4 cores then the OS will swap those out if it 'decides' that a given thread isn't making progress and another can.  


\[I'm not clear on how the OS determines whether a thread is making progress.\]  


Separately, a runtime like Tokio defaults to being multi-threaded.  And, by default, spawns as many machine threads as there are cores, and then uses async features to swap tasks among those threads.  


**My question**: why do we need a runtime like Tokio provides?  Why can't we just spawn lots of system threads and then let the OS deal with it?  Is it just an efficiency issue of talking to big-king OS less, is it about having better control over "not making progress", or is it something else (like not trusting some OSes)?  


(Thanks, I've just begun tackling async and machine practical parallelism.)

---

### Post 99
**r/learnrust** · score=14 · comments=14 · upvote_ratio=0.94 · age=1365d · [permalink](https://reddit.com/r/learnrust/comments/x2fl7m/how_to_easily_call_an_async_function_from_a_non/)

**How to easily call an async function from a non async function?**

Hey so i have this small app I've been working on for a little bit. And I've got everything working besides one small tiny little thing. I need to some how call an async function to send a web-hook to discord inside inside of a non aysnc function. All I'm told by the rust compiler is that it wont do anything unless i put ".await" at the end of it. But if i do that i get another error where .await needs to be inside of an async function.

Heres the code calling the async function

                let send_button = ui.button("Send insult to luna");
                let popup_id = ui.make_persistent_id("send_button_popup");
                if send_button.clicked() {
                    //TODO: Call the send_message function here
                    send_message(&self.insult); //This needs to be ran as async?
                    ui.memory().toggle_popup(popup_id);
                }

Heres the async function

    use webhook::client::{WebhookClient, WebhookResult};
    const IMAGE_URL: &'static str = "https://cdn.discordapp.com/avatars/292971545956188160/eab559efa07f0f3dd13d21ac5f26c4ce.png?size=1024";
    pub async fn send_message(msg: &str) -> WebhookResult<()> {
        let url = "https://canary.discord.com/api/webhooks/1014531600547074070/IAmOcsyW0QjAAsM6gKdVNrjgOxLoUZAjakURSjWjbuuC61GlJDL5cDxgobjP-kqTDosH";
        let client = WebhookClient::new(&url);
        let webhook_info = client.get_information().await?;
        println!("webhook: {:?}", webhook_info);
    
        client.send(|message| message
            .content(msg)
            .username("[redacted]")
            .avatar_url(IMAGE_URL)).await?;
    
        Ok(())
    }

---

### Post 100
**r/rust_gamedev** · score=14 · comments=0 · upvote_ratio=0.89 · age=2411d · [permalink](https://reddit.com/r/rust_gamedev/comments/dktdvc/i_wrote_a_chat_server_compatible_with_the/)

**I wrote a chat server compatible with The Maestros client**

The interface/API for [The Maestros](https://github.com/druerridge/tm_chat_server) chat servers is a very small JSON over TCP affair, so this was actually the first rust project I tried to tackle back in 2016.  I managed to dig myself into a pretty deep hole at the time using OO patterns, and borrowck caught up with me pretty fast.  Anyways, I was home sick for a couple days and thought I'd try it again with more experience under my belt.  The code is far from pretty, and I still have a major hang-up trying to get I/O to be truly async, but it finally works!  


video in-action  
[https://www.youtube.com/watch?v=aO7acfYkaBA](https://www.youtube.com/watch?v=aO7acfYkaBA)  


code:  
[https://github.com/druerridge/tm\_chat\_server](https://github.com/druerridge/tm_chat_server)  


Disclaimer: I worked on the game so I had access to the original source, making this process considerably easier :P

---

### Post 101
**r/learnrust** · score=13 · comments=3 · upvote_ratio=1.00 · age=518d · [permalink](https://reddit.com/r/learnrust/comments/1hlyb5d/val/)

**&**val**

Hey, guys, I'm new to Rust and right now I'm learning how to implement redis. I came across this piece of code:

 pub async fn write_frame(&mut self, frame: &Frame) -> io::Result<()> {
        match frame {
            Frame::Array(val) => {
                self.stream.write_u8(b'*').await?;

                self.write_decimal(val.len() as u64).await?;

                for entry in &**val {
                    self.write_value(entry).await?;
                }
            }
            _ => self.write_value(frame).await?,
        }
        self.stream.flush().await
    }

What is the point of "&**"? Here's the link to the full code https://github.com/tokio-rs/mini-redis/blob/tutorial/src/connection.rs#L171

---

### Post 102
**r/learnrust** · score=12 · comments=7 · upvote_ratio=0.93 · age=1888d · [permalink](https://reddit.com/r/learnrust/comments/mdq7n4/trying_to_learn_rust_trouble_with_async/)

**Trying to learn Rust, trouble with async**

I have no background in dev work but taught myself Python a few years ago for hobby projects and for help in my spreadsheet heavy job. I've been wanting to expand into another language so decided on Rust after being intrigued with the language. I need to create a Twitter bot to help with some tasks and thought it'd be good to try out as an easy first project, but I'm having trouble getting it to work.

[Here's what wrote up quickly to start trying](https://pastebin.com/84G42wtM). It compiles, but I noticed the `test` function doesn't seem to be called? Reading through the egg_mode docs + examples and some of Tokio's, and it implies I shouldn't need anything else to get some simple output. Both print functions output correctly, but `test` doesn't. I'm sure I'm missing something and being used to Python's obfuscation probably doesn't help. Any guidance would be very much appreciated!

---

### Post 103
**r/learnrust** · score=12 · comments=0 · upvote_ratio=1.00 · age=106d · [permalink](https://reddit.com/r/learnrust/comments/1r0xlc6/streamforge_a_kafkainspired_distributed_streaming/)

**StreamForge – A Kafka-inspired distributed streaming platform**

    Hey everyone! I've been learning Rust and decided to build something ambitious to really push my understanding. StreamForge is a distributed event-streaming platform (think Kafka, but educational-scale) built entirely in Rust
    
    What it is:
      - A multi-crate Cargo workspace with 6 crates: common, storage, protocol, raft, broker, and client
      - Custom segment-based log storage engine
      - A wire protocol layer for client-broker communication
      - A custom Raft consensus implementation (I tried openraft and the raft crate but ended up rolling my own for learning purposes)
      - An HTTP + TCP broker built on axum and tokio
    
    
      What I learned so far:
      - How Rust's borrow checker forces you to think carefully about data ownership (especially with mutable references across method calls)
      - Practical async Rust with tokio, including Framed streams with SinkExt/StreamExt
      - Building segment-based append-only logs with proper file rotation
      - The basics of Raft consensus and distributed state machines
    
    
      Honest disclaimer: I'm new to Rust — this is a learning project, not production software. The code likely has non-idiomatic patterns, and I'd genuinely appreciate constructive feedback on how to improve. I'm not claiming this replaces Kafka —
      it's a vehicle for learning systems programming in Rust.
    
    
      Looking for feedback on:
      - Idiomatic Rust patterns I might be missing
      - Storage engine design (segment rolling, index files)
      - Any obvious architectural red flags
      - Error handling and async patterns
    

GitHub: [https://github.com/kran46aditya/streamForge](https://github.com/kran46aditya/streamForge)



---

### Post 104
**r/learnrust** · score=12 · comments=6 · upvote_ratio=1.00 · age=556d · [permalink](https://reddit.com/r/learnrust/comments/1gtnrbs/why_do_i_need_to_manually_shutdown_my_tokio/)

**Why do I need to manually shutdown my Tokio runtime to avoid getting a panic? Am I doing something wrong?**

I have this very basic code where I'm creating a Tokio runtime and use it to spawn 2 tasks

```rust
use std::time::Duration;
use tokio::runtime::Builder;
use tokio::task::JoinSet;

#[tokio::main]
async fn main() {
    let runtime = Builder::new_multi_thread()
        .worker_threads(1)
        .enable_time()
        .build()
        .unwrap();

    let mut set = JoinSet::new();

    set.spawn_on(
        async {
            println!("Task 1: start");
            tokio::time::sleep(Duration::from_secs(10)).await;
            println!("Task 1: end");
        },
        runtime.handle(),
    );

    set.spawn_on(
        async {
            println!("Task 2: start");
            tokio::time::sleep(Duration::from_secs(5)).await;
            println!("Task 2: end");
        },
        runtime.handle(),
    );

    set.join_all().await;
    println!("All tasks completed");

    // Why do I need to manually shutdown the runtime? All my tasks finished executing
    runtime.shutdown_background();
    println!("Runtime shut down");
}
```

However if I remove the line `runtime.shutdown_background();` (and the following `println!` statement) I'm getting the following:

```
Task 1: start
Task 2: start
Task 2: end
Task 1: end
All tasks completed
thread 'main' panicked at /home/my_name/.cargo/registry/src/index.crates.io-6f17d22bba15001f/tokio-1.41.1/src/runtime/blocking/shutdown.rs:51:21:
Cannot drop a runtime in a context where blocking is not allowed. This happens when a runtime is dropped from within an asynchronous context.
stack backtrace:
   0: rust_begin_unwind
             at /rustc/f6e511eec7342f59a25f7c0534f1dbea00d01b14/library/std/src/panicking.rs:662:5
   1: core::panicking::panic_fmt
             at /rustc/f6e511eec7342f59a25f7c0534f1dbea00d01b14/library/core/src/panicking.rs:74:14
   2: tokio::runtime::blocking::shutdown::Receiver::wait
             at /home/my_name/.cargo/registry/src/index.crates.io-6f17d22bba15001f/tokio-1.41.1/src/runtime/blocking/shutdown.rs:51:21
   3: tokio::runtime::blocking::pool::BlockingPool::shutdown
             at /home/my_name/.cargo/registry/src/index.crates.io-6f17d22bba15001f/tokio-1.41.1/src/runtime/blocking/pool.rs:263:12
   4: <tokio::runtime::blocking::pool::BlockingPool as core::ops::drop::Drop>::drop
             at /home/my_name/.cargo/registry/src/index.crates.io-6f17d22bba15001f/tokio-1.41.1/src/runtime/blocking/pool.rs:284:9
   5: core::ptr::drop_in_place<tokio::runtime::blocking::pool::BlockingPool>
             at /rustc/f6e511eec7342f59a25f7c0534f1dbea00d01b14/library/core/src/ptr/mod.rs:574:1
   6: core::ptr::drop_in_place<tokio::runtime::runtime::Runtime>
             at /rustc/f6e511eec7342f59a25f7c0534f1dbea00d01b14/library/core/src/ptr/mod.rs:574:1
   7: tokio_runtime_test::main::{{closure}}
             at ./src/main.rs:39:1
   8: tokio::runtime::park::CachedParkThread::block_on::{{closure}}
             at /home/my_name/.cargo/registry/src/index.crates.io-6f17d22bba15001f/tokio-1.41.1/src/runtime/park.rs:281:63
   9: tokio::runtime::coop::with_budget
             at /home/my_name/.cargo/registry/src/index.crates.io-6f17d22bba15001f/tokio-1.41.1/src/runtime/coop.rs:107:5
  10: tokio::runtime::coop::budget
             at /home/my_name/.cargo/registry/src/index.crates.io-6f17d22bba15001f/tokio-1.41.1/src/runtime/coop.rs:73:5
  11: tokio::runtime::park::CachedParkThread::block_on
             at /home/my_name/.cargo/registry/src/index.crates.io-6f17d22bba15001f/tokio-1.41.1/src/runtime/park.rs:281:31
  12: tokio::runtime::context::blocking::BlockingRegionGuard::block_on
             at /home/my_name/.cargo/registry/src/index.crates.io-6f17d22bba15001f/tokio-1.41.1/src/runtime/context/blocking.rs:66:9
  13: tokio::runtime::scheduler::multi_thread::MultiThread::block_on::{{closure}}
             at /home/my_name/.cargo/registry/src/index.crates.io-6f17d22bba15001f/tokio-1.41.1/src/runtime/scheduler/multi_thread/mod.rs:87:13
  14: tokio::runtime::context::runtime::enter_runtime
             at /home/my_name/.cargo/registry/src/index.crates.io-6f17d22bba15001f/tokio-1.41.1/src/runtime/context/runtime.rs:65:16
  15: tokio::runtime::scheduler::multi_thread::MultiThread::block_on
             at /home/my_name/.cargo/registry/src/index.crates.io-6f17d22bba15001f/tokio-1.41.1/src/runtime/scheduler/multi_thread/mod.rs:86:9
  16: tokio::runtime::runtime::Runtime::block_on_inner
             at /home/my_name/.cargo/registry/src/index.crates.io-6f17d22bba15001f/tokio-1.41.1/src/runtime/runtime.rs:370:45
  17: tokio::runtime::runtime::Runtime::block_on
             at /home/my_name/.cargo/registry/src/index.crates.io-6f17d22bba15001f/tokio-1.41.1/src/runtime/runtime.rs:342:13
  18: tokio_runtime_test::main
             at ./src/main.rs:38:5
  19: core::ops::function::FnOnce::call_once
             at /rustc/f6e511eec7342f59a25f7c0534f1dbea00d01b14/library/core/src/ops/function.rs:250:5
note: Some details are omitted, run with `RUST_BACKTRACE=full` for a verbose backtrace.
```

Could you please explain me why I need to manually call `runtime.shutdown_background()`? My 2 tasks have already finished their execution.

Do we always need to manually shutdown a runtime like this even from the main thread of the program? Is there something wrong in my code?

Thanks for your answers

---

### Post 105
**r/learnrust** · score=12 · comments=2 · upvote_ratio=0.93 · age=834d · [permalink](https://reddit.com/r/learnrust/comments/1apoj5q/how_to_handle_multiple_websocket_connections_in/)

**How to handle multiple websocket connections in parallel**

Hello,

I'm looking for feedbacks from experienced rust developers in order to choose the most relevant solution to tackle my problematic.

## Context
New rustacean here.
I know my topic is not a new one but after digging in various existing online resources (see a non exhaustive list below), I'm still not confident of the most idiomatic/efficient way to handle my use case.

Reddit posts:
- https://www.reddit.com/r/rust/comments/dndqim/seeking_advice_how_to_architect_a_highly/
- https://www.reddit.com/r/rust/comments/mzi5m8/correct_way_of_handling_multiple_infinite/
- https://www.reddit.com/r/rust/comments/jyff9s/how_do_i_effectively_manage_threads_with_tokio_in/

Rust forum:
- https://users.rust-lang.org/t/how-to-tokio-join-on-a-vector-of-futures/73233
- https://users.rust-lang.org/t/how-to-handle-a-vector-of-async-function-pointers/39804/3

StackOverflow:
- https://stackoverflow.com/questions/75836002/what-is-the-benefit-of-using-tokio-instead-of-os-threads-in-rust

Blog posts:
- https://ryhl.io/blog/async-what-is-blocking/
- https://tokio.rs/tokio/topics/bridging#other-approaches

## Use case
1) Listen to multiple websocket servers continuously in parallel and process incoming messages before storing the result in redis. Each task (ie, listening to one websocket channel) is independent and does not need to communicate with other tasks.
2) I should be able to stop one or some specific running tasks if I receive an external signal (coming from a periodic rest API that I call every 10 sec for example).

### My original approach

- For **1**: as each task won't complete (because I want to process websocket messages without interruption), I thought about spawning a dedicated OS threads for running each connection and listenning to the websocket server asynchronously.
- For **2**: Every time I receive a ws message, I check if I received the external signal and I break the loop. I'm not fan of this approach because if I don't receive a new message I'm dead. I discovered recently the macro select!. Do you think I can have something like:
    >  -> Keep processing incoming messages
    > -> Received stop signal ? stop process messages and close ws connection
  Each

### My attempts

For my tests I used Binance tick public ws API on 12 pairs.
I tried some approaches that seemed to work but I'm not able to choose the right one and explain why.
All the code snippets compile.

#### Cargo.toml (in case you want to test)

```toml
[package]
name = "rust-sandbox"
version = "0.1.0"
edition = "2021"

[dependencies]
tokio-tungstenite = { version = "0.21.0", features = ["native-tls"] }
futures = "0.3.30"
tokio = { version = "1.36.0", features = ["full"] }
log = "0.4.20"
fast_log = {version = "1.6.12"}
serde = { version = "1.0.196", features = ["derive"] }
serde_json = "1.0.113"
```

### join! each JoinHandle stored in a vec

```rust
use futures::{SinkExt, StreamExt};
use tokio_tungstenite::connect_async;
use tokio_tungstenite::tungstenite::protocol::Message;

const PAIRS: [&str; 12] = [
    "btcusdt@bookTicker",
    "ethusdt@bookTicker",
    "adausdt@bookTicker",
    "xrpusdt@bookTicker",
    "dogeusdt@bookTicker",
    "ltcusdt@bookTicker",
    "linkusdt@bookTicker",
    "dotusdt@bookTicker",
    "maticusdt@bookTicker",
    "vetusdt@bookTicker",
    "solusdt@bookTicker",
    "shibusdt@bookTicker",
];

#[tokio::main]
async fn main() {
    let mut handles = Vec::with_capacity(PAIRS.len());
    for pair in &PAIRS {
        // This call will make them start running in the background immediately.
        handles.push(tokio::spawn(async move {
            handle_websocket(pair).await;
        }));
    }

    for handle in handles {
        let _ = tokio::join!(handle);
    }
}

async fn handle_websocket(pair: &str) {
    let url = "wss://stream.binance.com/stream";

    // connect to socket
    match connect_async(url).await {
        Err(e) => {
            eprintln!("Error connecting to the WebSocket: {:?}", e);
        }
        Ok((mut socket, _)) => {
            println!("Successfully connected to the WebSocket for pair {}", pair);

            // create message
            let message = format!(
                r#"{{"method": "SUBSCRIBE", "params": [ "{}"],"id":1}}"#,
                pair
            );

            // send message
            if let Err(e) = socket.send(Message::from(message)).await {
                eprintln!("Error sending message: {:?}", e);
            }

            // continuously listen to incoming messages
            while let Some(Ok(raw_message)) = socket.next().await {
                println!(
                    "#{:?} - {:?}",
                    std::thread::current().id(),
                    raw_message.into_text().unwrap()
                );
            }
        }
    }
}
```

### await each JoinHandle stored in a vec

```rust
use futures::{SinkExt, StreamExt};
use tokio_tungstenite::connect_async;
use tokio_tungstenite::tungstenite::protocol::Message;

// const PAIRS: [&str; 12] = [ same code

#[tokio::main]
async fn main() {
    let mut handles = Vec::with_capacity(PAIRS.len());
    for pair in &PAIRS {
        // This call will make them start running in the background immediately.
        handles.push(tokio::spawn(handle_websocket(pair)));
    }

    for handle in handles {
        handle.await.unwrap();
    }
}

// async fn handle_websocket(pair: &str) { same code
```

### spawn OS thread + new tokio runtime with block_on

```rust
use futures::{SinkExt, StreamExt};
use std::thread;
use tokio_tungstenite::connect_async;
use tokio_tungstenite::tungstenite::protocol::Message;

// const PAIRS: [&str; 12] = [ same code

fn main() {
    let mut threads = Vec::with_capacity(PAIRS.len());
    for pair in &PAIRS {
        threads.push(
            thread::Builder::new()
                .name(format!("thread_{pair}"))
                .spawn(move || {
                    tokio::runtime::Runtime::new().unwrap().block_on(async {
                        handle_websocket(pair).await;
                    });
                }),
        );
    }

    for thread in threads {
        let _ = thread.expect("The thread has panicked").join();
    }
}

// async fn handle_websocket(pair: &str) { same code

```

### create a runtime and call multiple runtime.spawn

```rust
use futures::{SinkExt, StreamExt};
use tokio_tungstenite::connect_async;
use tokio_tungstenite::tungstenite::protocol::Message;

// const PAIRS: [&str; 12] = [ same code

// https://tokio.rs/tokio/topics/bridging
fn main() {
    let runtime = Builder::new_multi_thread().enable_all().build().unwrap();

    let mut handles = Vec::with_capacity(PAIRS.len());
    for pair in &PAIRS {
        handles.push(runtime.spawn(handle_websocket(pair)));
    }

    // Do something time-consuming while the background tasks execute.
    std::thread::sleep(Duration::from_millis(750));
    println!("Finished time-consuming task.");

    // Wait for all of them to complete.
    for handle in handles {
        // The `spawn` method returns a `JoinHandle`. A `JoinHandle` is
        // a future, so we can wait for it using `block_on`.
        runtime.block_on(handle).unwrap();
    }
}

// async fn handle_websocket(pair: &str) { same code
```

Are those solutions all valid and efficient ? which one is the most suited for the job ?

Cheers,

---

### Post 106
**r/learnrust** · score=12 · comments=21 · upvote_ratio=0.94 · age=2195d · [permalink](https://reddit.com/r/learnrust/comments/gp519u/most_efficient_crossplatform_way_to_read_10000/)

**Most efficient cross-platform way to read 10000+ files, each around 30KB?**

Hi,

as part of a savegame analysis extension module written in Rust, I have to read and parse loads of small files (all stored on an SSD): \`14395 files with average filesize 29.8KiB\`.

The big bottleneck right now is definitely the file loading. That's apparent when I run the savegane analyzer after bootup; the first time it takes 30s or so, and the second time, when Linux has cached all the text files to RAM, it goes in a split second.

I'm using plain \`std::fs::read\` to read each file. I also tried to multithread the file loading; with 18 threads doing \`std::fs::read\` in parallel. Unfortunately though, multithreading doesn't seem to result in a big time difference.

I was thinking if the newly stabilized async feature might help here. I've looked at tokio and async-std, and their async file reading implementations seem to be just a thread pool based wrapper around the basic synchronous stdlib file reading function. I haven't personally tried it yet, but I'm skeptic if tokio's and async-std's file reading implementation work any faster than mine, considering we're both using the same approach with a thread pool.

Is there a crate for cross-platform \_truly\_ asynchronous file reading? Or is there some other approach that might help to speed up file opening?

---

### Post 107
**r/learnrust** · score=11 · comments=13 · upvote_ratio=1.00 · age=187d · [permalink](https://reddit.com/r/learnrust/comments/1p2uoey/rust_async_vs_os_threads/)

**Rust async vs OS threads**

Hi guys,

I have been trying to learn `async` in Rust (tbh, first time looking at `async` in general) and I am trying to wrap my head about it. Mostly, I want to understand the differences to traditional OS threads (I understand the principle, but I think I still fail to have the right mindset).

In an attempt to understand better what is happening, I tried the following example:

```rust
#[tokio::main] async fn main() -> Result<(), Box<dyn Error>> {
    let main_thread = std::thread::current().id();
    println!("main thread id: {:?}", main_thread);
    tokio::spawn(async move {
        let spawn_thread = std::thread::current().id();
        println!("1: spawned task thread id: {:?}", spawn_thread);
        tokio::spawn(async move {
            let spawn_thread = std::thread::current().id();
            println!("2: spawned task thread id: {:?}", spawn_thread);
            for i in 1..10 {
                println!("2: {i}");
                tokio::time::sleep(tokio::time::Duration::from_secs(2)).await;
            } });
        println!("awaiting timeout in 1");
        tokio::time::sleep(tokio::time::Duration::from_secs(2)).await;
        for i in 1..10 {
            println!("1: {i}"); println!("1: Waiting 20 secs");
            std::thread::sleep(std::time::Duration::from_secs(20));
        }
    });
    println!("Timeout in main");
    std::thread::sleep(std::time::Duration::from_secs(20));
    Ok(())
}
```

And the output is the following:

```txt
main thread id: ThreadId(1)
Timeout in main
1: spawned task thread id: ThreadId(24)
awaiting timeout in 1
2: spawned task thread id: ThreadId(24)
2: 1
2: 2
1: 1
1: Waiting 20 secs
2: 3
2: 4
2: 5
2: 6
2: 7
2: 8
2: 9
1:
2 1: Waiting 20 secs
```

What I was trying to achieve was understanding if the `async` tasks were running on the same thread, so that the `thread::sleep` on the second `for` loop should have blocked the entire thread, meaning the first for loop wouldn't print anything, because although it is yielding to the runtime while waiting, the entire thread should be blocked.

I am clearly missing something here. Can you help me understand this better?

This leaves me to my ultimate question: if I have a complicated parallelized application (using OS threads) and one of the threads could actually leverage `async` for some concurrent work (which I believe is a legit use case, please let me know if I'm wrong), how can I make sure that the `async` runtime won't be blocked by some blocking operation I do somewhere? I'm probably looking at this from a wrong perspective, I appreciate the patience!

Thanks in advance!

---

### Post 108
**r/learnrust** · score=11 · comments=10 · upvote_ratio=1.00 · age=582d · [permalink](https://reddit.com/r/learnrust/comments/1g9j5mr/how_to_debug_memory_leak_growth_with_async/)

**How to debug memory leak / growth with async?**

Hello. I just wrote my first server app with Rust and async.

It receives data from web sockets, hydrates it with additional data from some APIs, calculates simple image hashes, and records it in DB (Postgres).

The memory usage started at around 50 MB, and less than a day later, it was already ~~120~~ ~~146~~ ~~156~~ 158 and growing.

I tried adding timeouts to tokio::spawns, adding timeouts to all requests, checked possible deadlocks with Arc Mutexes, but it seems didn't help.

Which steps should I take to resolve the issue? And which tools would u use?

P.S. The only data the app keeps around is special access tokens (mostly 1 but can grow maybe to 5) but it's just strings. They are replaced every hour and the quantity is decreased to one) And a DB connection pool. All other data is destroyed after processing. The stream of data is uneven, so sometimes maybe many items will be received and processed at once.

---

### Post 109
**r/learnrust** · score=11 · comments=6 · upvote_ratio=0.92 · age=1384d · [permalink](https://reddit.com/r/learnrust/comments/wn29h1/help_understanding_complex_function_declaration/)

**Help understanding complex function declaration**

I'm new to Rust and am still trying to wrap my head around various things. Can someone please help me understand the declaration of this function?

    use tokio_util::io::StreamReader;
    use bytes::Bytes;
    #[get("/proxy")]
    async fn proxify() -> rocket::response::Stream<StreamReader<impl rocket::futures::Stream<Item = Result<Bytes, std::io::Error>>, Bytes>> {
        let url = reqwest::Url::parse("https://www.rust-lang.org/static/images/rust-logo-blk.svg").unwrap();
        let client = reqwest::Client::new();
        let response = client.get(url).send().await.unwrap();
    
    use rocket::futures::TryStreamExt; // for map_err() call below:
        let reader = StreamReader::new(response.bytes_stream().map_err(|e| std::io::Error::new(std::io::ErrorKind::Other, e)));
        rocket::response::Stream::chunked(reader, 4096)
    } 

The main parts that confuse me are the \`impl ...\` and the \`Item = ...\` portions of the return type. My guess is that it has something to do with making the tokio  
 version of StreamReader work correctly as a rocket response type, but I don't really get it. 

If someone could either explain it or point me to the places in Rust docs that explain what these syntax features are, I would be very grateful!

---

### Post 110
**r/rust** · score=10 · comments=10 · upvote_ratio=0.78 · age=665d · [permalink](https://reddit.com/r/rust/comments/1egr3fs/trying_to_understand_tokio_async/)

**Trying to understand Tokio async**

I'm exploring tokio, trying to code ideas to deeply understand the async flow of it. 
I wrote this piece:
```rust
use std::{thread::sleep, time::Duration};

fn sleep_some_time() {
    println!("Inside: Before Sleep");
    sleep(Duration::from_secs(10));
    println!("After: Inside Sleep");
}

#[tokio::main]
async fn main() {
    println!("Before spawn");
    let task = tokio::task::spawn(async move {
        sleep_some_time(); 
    });
    let _ = tokio::time::sleep(tokio::time::Duration::from_millis(1));

    println!("After Spawn");
    let _ = task.await;
    println!("After await");
}
```

I *want* to block the async thread, that's why I'm using std::thread::sleep, so, by my understanding, what should happen is:
1) Prints "Before Spawn"
2) Tokio creates the async task
3) The tokio::time::sleep should yield the main function and the sleep_some_time should run
4) Prints "Inside: Before Sleep"
5) Sleeps for 10 seconds
6) Prints "Inside: After Sleep"
7) Returns and goes back to the main function
8) The main function prints "After spawn", awaits the task (That has finished) and prints "After await".

The thing is that the output of this results in:
- Before spawn
- After Spawn
- Inside: Before Sleep
- After: Inside Sleep
- After await

What am I misunderstanding? 

---

### Post 111
**r/rust** · score=10 · comments=1 · upvote_ratio=0.75 · age=686d · [permalink](https://reddit.com/r/rust/comments/1e019tc/tutorial_rust_async_in_practice_tokioselect/)

**[tutorial] Rust async in practice - tokio::select! & cancellation safety**

(no body — link/image post)

---

### Post 112
**r/rust** · score=10 · comments=3 · upvote_ratio=0.86 · age=725d · [permalink](https://reddit.com/r/rust/comments/1d61a75/how_to_prevent_infinite_logging_loop_with/)

**How to Prevent Infinite Logging Loop with Tokio-Tracing and Hyper in a Custom Subscriber in Rust?**

# Context:

I'm creating a Tokio tracing subscriber that captures logs from tracing instrumented libraries and exports them to a backend service using the hyper crate. However, `hyper` is also instrumented with Tokio tracing, which causes an infinite logging loop because the logs generated by `hyper` are captured and exported by my subscriber.

Please note that the application integrating with my `Subscriber` might also use the `hyper` crate. I only want to suppress tracing events emitted from `hyper` due to its usage within my Tokio subscriber's implementation, not from the application's use of `hyper`. Adding a filter for hyper as suggested in the linked question would suppress all events from `hyper`, regardless of where it is used. I've provided more details in the example code and problem statement below.

Here’s a simplified version of my code, self-contained and runnable (including the solution I tried to suppress the logs from `hyper` crate):

    /*
    hyper = { version = "0.14.7", features = [ "full" ] }
    tokio = { version = "1.33.0", features = ["full"] }
    tracing = "0.1.25"
    tracing-core = "0.1"
    pin-project = "1.1.3"
    tracing-subscriber = "0.3.17"
    */
    
    use pin_project::pin_project;
    use std::future::Future;
    use std::pin::Pin;
    use std::task::{Context, Poll};
    use tracing::info;
    use tracing::Event;
    use tracing::Metadata;
    use tracing::Subscriber;
    use tracing_core::span::Id;
    use tracing_core::span::Record;
    
    // Define a task-local variable for suppression
    tokio::task_local! {
        static SUPPRESSED: bool;
    }
    
    struct SimpleSubscriber;
    
    impl Subscriber for SimpleSubscriber {
        fn enabled(&self, _metadata: &Metadata<'_>) -> bool {
            !is_logging_suppressed()
        }
    
        fn new_span(&self, _: &tracing::span::Attributes<'_>) -> Id {
            Id::from_u64(10)
        }
    
        fn event(&self, event: &Event<'_>) {
            if is_logging_suppressed() {
                return;
            }
    
            // Extract the required metadata before moving into the async context
            let target = event.metadata().target().to_string();
            let name = event.metadata().name().to_string();
            let level = event.metadata().level().clone();
    
            let suppressed_future = SUPPRESSED.scope(true, async move {
                // the actual logging event, the hyper tracing event generated here should be suppressed
                hyper_wrapper::make_hyper_call("mock_upload_event", &target, &name, &level).await;
            });
    
            let suppress_logging_future = SuppressLogging {
                inner: suppressed_future,
            };
    
            // Use tokio::spawn instead of spawn_local
            tokio::task::spawn(suppress_logging_future);
        }
    
        fn record(&self, _: &Id, _: &Record<'_>) {}
    
        fn record_follows_from(&self, _: &Id, _: &Id) {}
    
        fn enter(&self, _: &Id) {}
    
        fn exit(&self, _: &Id) {}
    }
    
    #[pin_project]
    struct SuppressLogging<F> {
        #[pin]
        inner: F,
    }
    
    impl<F: Future> Future for SuppressLogging<F> {
        type Output = F::Output;
    
        fn poll(self: Pin<&mut Self>, cx: &mut Context<'_>) -> Poll<Self::Output> {
            let this = self.project();
            this.inner.poll(cx)
        }
    }
    
    fn is_logging_suppressed() -> bool {
        SUPPRESSED.try_with(|val| *val).unwrap_or(false)
    }
    
    #[tokio::main]
    async fn main() {
        let subscriber = SimpleSubscriber;
        tracing::subscriber::set_global_default(subscriber)
            .expect("Setting default subscriber failed.");
    
        // Make a small Hyper call in the main method
        lib::some_func().await;
    }
    
    // Define the module within the same file
    mod lib {
        use tracing::info;
        use tracing_core::Level;
    
        pub async fn some_func() {
            // this should be logged
            info!(name: "this-is-also-logged", "test");
    
            // the tracing event generated by hyper crate should not be suppressed.
            super::hyper_wrapper::make_hyper_call("main method", "main", "startup", &Level::INFO).await;
        }
    }
    
    mod hyper_wrapper {
        use hyper::Client;
        use hyper::Uri;
        use tracing_core::Level;
    
        pub async fn make_hyper_call(context: &str, target: &str, name: &str, level: &Level) {
            let client = Client::new();
            let uri = "http://www.google.com".parse::<Uri>().unwrap();
            let response = client.get(uri).await;
            match response {
                Ok(_response) => {
                    //let _body = hyper::body::to_bytes(response).await.unwrap();
                    println!(
                        "{} - [{}] - {} - {} ",
                        context,
                        level,
                        target,
                        name,
                    );
                }
                Err(e) => {
                    println!("{} - [{}] - {} - {} - Error: {:?}", context, level, target, name, e);
                }
            }
        }
    }

# Problem Statement:

* I am creating a Tokio tracing subscriber, which gets the logs from the tokio-tracing instrumented libraries, and exports them to some backend service using (say) `hyper`.
* Now the `hyper` the crate is also instrumented with Tokio tracing, which results in the logs from this crate being received by the event() method of my subscriber and getting exported. This results in an infinite logging loop.
* While I can create a filter to remove all logs emitted from the hyper crate, this crate might also be used by applications that depend on my crate or by other libraries these applications use. And the application developers might not want logs from their hyper usage to be filtered out.
* So, I want to filter only the logs generated by the `hyper` crate from within my subscriber implementation. I tried using `tokio::task_local` to set the suppression flag within my subscriber, and then use that to decide whether to export the logs or not. However, task\_local won't be propagated across multiple async calls made within the hyper crate.

# Question:

What is the best way to achieve this? How can I filter out the logs generated by the `hyper` crate within my subscriber implementation without affecting the logs generated by the `hyper` crate in other parts of the application?

Please note that `hyper` is just one of those crates. My Subscriber would be using other crates like `reqwest` and `tonic` and it would be the same issue with them.

**About the example:**

1. `SimpleSubscriber` is my subscriber to process the logs generated through the tokio-tracing library. This would be published as a crate.
2. `fn main` would be part of the application which configures my crate, and also uses the library/module named `lib`.
3. Library `lib` invoke `info!` macro to do logging, and also uses `hyper` crate to send some HTTP request for its purpose. The logs generated through `lib` module (using `info!` and internally within `hyper` should be exported through my subscriber.
4. Now my subscriber also uses `hyper` crate through `event()` -> `make_hyper_call`, and I don't want the logs generated by `hyper` usage within my subscriber to be lopped back, and exported. As this will cause an infinite loop.
5. I tried using `tokio::task_local` flag named `SUPPRESSED`, and propagating it to async tasks through the future wrapper `SuppressLogging`, however, the flag is not getting propagated to all the chain of async calls within the `hyper` crate. So no suppression is happening.

---

### Post 113
**r/learnrust** · score=10 · comments=3 · upvote_ratio=0.92 · age=60d · [permalink](https://reddit.com/r/learnrust/comments/1s62kn7/help_wanted_httpress_a_rust_http_benchmarking/)

**Help Wanted: httpress - a rust http benchmarking library**

https://github.com/GabrielTecuceanu/httpress

httpress is a http benchmarking library (and also cli tool), that I have been working on for the last couple of months. It started as a way for me to learn tokio (the rust async runtime), I build the cli first, but then started focusing more on the library part and I realized that maybe this could be useful.

The api is pretty flexible:

* you can provide custom load functions

```rust
    .rate_fn(|ctx: RateContext| {
        let progress = (ctx.elapsed.as_secs_f64() / 10.0).min(1.0);
        100.0 + (900.0 * progress)  // ramp from 100 to 1000 req/s
    })
```

* generate custom requests

```rust
    .request_fn(|ctx: RequestContext| {
        let user_id = ctx.request_number % 100;
        RequestConfig {
            url: format!("http://localhost:3000/user/{}", user_id),
            method: HttpMethod::Get,
            headers: HashMap::new(),
            body: None,
        }
    })
```

* add hooks that execute before the request is sent (useful for circuit breakers, conditional execution, etc.)

```rust
    .before_request(|ctx: BeforeRequestContext| {
        let failure_rate = ctx.failed_requests as f64 / ctx.total_requests.max(1) as f64;
        if failure_rate > 0.5 && ctx.total_requests > 100 {
            HookAction::Abort
        } else {
            HookAction::Continue
        }
    })
```

* and hooks that execute after the request is sent (useful for collecting custom metrics, retry logic, etc.)

```rust
    .after_request(|ctx: AfterRequestContext| {
        if let Some(status) = ctx.status {
            if status >= 500 {
                return HookAction::Retry;
            }
        }
        HookAction::Continue
    })
    .max_retries(3)
```

You could integrate this in a CI pipeline along side your other tests. 

An example of this can be found here: [httpress-example](https://github.com/GabrielTecuceanu/httpress-example)

# Seeking contributors

I am college student balancing a few projects, and I've been looking for help.

I opened a couple issues with the tag `good first issue`. Most of them can be implemented in about 30min - 1h of work. If you want you can take a look over here: [issues](https://github.com/GabrielTecuceanu/httpress/issues)

I also just added a [roadmap](https://github.com/GabrielTecuceanu/httpress?tab=readme-ov-file#roadmap) section in the readme, so if you want to help you can also try implementing one of those features.

Any feedback / questions are welcomed.

---

### Post 114
**r/learnrust** · score=10 · comments=3 · upvote_ratio=1.00 · age=333d · [permalink](https://reddit.com/r/learnrust/comments/1lmoyk1/async_function_with_trait_and_dynamic_dispatch/)

**Async function with trait and dynamic dispatch.**

How do i make this compile without using async\_trait crate?

    ```rust
    pub trait Module {
        async fn initialize(&self);
    }
    
    pub struct Module1 {
        name: String,
    }
    
    pub struct Module2 {
        name: String,
    }
    
    impl Module for Module1 {
        async fn initialize(&self) {
            print!("{}", self.name);
        }
    }
    
    impl Module for Module2 {
        async fn initialize(&self) {
            print!("{}", self.name);
        }
    }
    
    #[cfg(test)]
    mod tests {
        use super::*;
        #[tokio::test]
        async fn test_basics() {
            let mut modules: Vec<Box<dyn Module>> = Vec::new();
    
            let mod1 = Module1 {
                name: "name1".to_string(),
            };
            let mod2 = Module2 {
                name: "name2".to_string(),
            };
    
            modules.push(Box::new(mod1));
            modules.push(Box::new(mod2));
        }
    }
    ```
    
    
    

---

### Post 115
**r/learnrust** · score=10 · comments=0 · upvote_ratio=0.92 · age=405d · [permalink](https://reddit.com/r/learnrust/comments/1k164l2/sync_tui_and_async_api_calls_best_practices/)

**Sync TUI and Async API calls best practices**

Hi everyone,

I’m working on refactoring a Rust game with a live terminal UI (using ratatui) and an async backend that calls an LLM API to drive some parts of the gameplay. The main challenge I’m facing is figuring out *how to structure the app properly* to handle both synchronous UI updates and asynchronous API calls without blocking the UI thread.

Here’s a rough idea of my current setup:
- I have a GameState struct that holds gameplay data and conversation history with the AI.
- I run an event loop that captures terminal events and updates the UI.
- When a certain event triggers an API call, I need to spawn an async task that waits for the API response.
- Once the response is back, it needs to be injected into the GameState and re-rendered to the live UI.

I’m using tokio for async and spawning a task for each API request, but I’m not sure if this is the idiomatic way to go. Right now, I just spawn a new task whenever needed, and use a channel to send the result back to the main loop. It works but feels messy and unstructured.

So my main questions are:
- What are the mental models or design patterns for mixing sync UI loops with async logic in Rust?
- Should I have a dedicated async task manager that owns the API logic and communicates with the UI?
- Is it fine to spawn a new task every time, or should there be a persistent task runner handling all async jobs?
- How should I architect the communication between the sync event handler and the async operations?

Any patterns, crates, or example repos you can point me to would be a huge help. I’ve seen lots of examples of async servers and async clients, but not many combining it cleanly with a live UI.

Thanks 🦀 

---

### Post 116
**r/rust** · score=9 · comments=4 · upvote_ratio=0.80 · age=707d · [permalink](https://reddit.com/r/rust/comments/1djejjf/async_ffi_between_rust_and_c/)

**Async FFI between Rust and C**

Hello.

It's hard to find actual info on the topic. I haven't even found many projects to take an inspiration from.

My goal is a static rust library performing asynchronous tasks, which will be called by our C/C++ codebase through the FFI API. Consider this the first step of the transition to rust.

Through trial and error I iterated to the solution below. I'm not a rustacean for long, so please provide feedback. Is there anything I can do better? Am I going in the right direction? I'd like to gradually replace other parts of our system this way.

I'm completely ok with polling, but eventually the idea is to drop a global/static tokio runtime that I'll give individual tasks to. The API will return a data context that the executing code stores information in, and the rest of the API can work with it. All dynamic data needs to be released through the same API as well.

As a nice and short example, I'm posting an encapsulation of the reqwest http client usable from C.

    // lib.rs
    use tokio::runtime::Runtime;
    use reqwest::Client;
    use std::sync::{Arc, Mutex};
    use once_cell::sync::Lazy;
    use std::{ffi::{CStr, CString}, ptr, os::raw::c_char};
    
    static RUNTIME: Lazy<Runtime> = Lazy::new(|| {
        Runtime::new().unwrap()
    });
    
    pub struct ReqwestContext {
        complete: bool,
        body: Option<String>,
    }
    
    #[no_mangle]
    pub extern "C" fn reqwest_send(url: *const c_char) -> *mut Arc<Mutex<ReqwestContext>> {
        let url = unsafe { CStr::from_ptr(url).to_str().unwrap().to_string() };
        let reqwest_context = Arc::new(Mutex::new(ReqwestContext {
            complete: false,
            body: None,
        }));
        let reqwest_context_clone = reqwest_context.clone();
        let future = async move {
            let client = Client::new();
            let result = client.get(&url).send().await;
            let body = result.unwrap().text().await.unwrap();
    
            let mut result = reqwest_context.lock().unwrap();
            result.complete = true;
            result.body = Some(body);
        };
    
        RUNTIME.spawn(future);
    
        Box::into_raw(Box::new(reqwest_context_clone))
    }
    
    #[no_mangle]
    pub extern "C" fn reqwest_is_complete(reqwest_context: *mut Arc<Mutex<ReqwestContext>>) -> bool {
        let reqwest_context = unsafe {
            assert!(!reqwest_context.is_null());
            &*reqwest_context
        };
        let result = reqwest_context.try_lock();
        if result.is_ok() { result.unwrap().complete } else { false }
    }
    
    #[no_mangle]
    pub extern "C" fn reqwest_get_body(reqwest_context: *mut Arc<Mutex<ReqwestContext>>) -> *const c_char {
        let reqwest_context = unsafe {
            assert!(!reqwest_context.is_null());
            &*reqwest_context
        };
        let result = reqwest_context.try_lock();
        if result.is_ok() {
            if let Some(body) = result.unwrap().body.as_ref() {
                let c_str = CString::new(body.as_str()).unwrap();
                return c_str.into_raw();
            }
        }
        ptr::null()
    }
    
    #[no_mangle]
    pub extern "C" fn reqwest_free_body(s: *mut c_char) {
        if s.is_null() { return }
        unsafe {
            drop(CString::from_raw(s))
        };
    }
    
    #[no_mangle]
    pub extern "C" fn reqwest_free(reqwest_context: Box<Arc<Mutex<ReqwestContext>>>) {
        drop(reqwest_context);
    }

    // main.c
    #include <stdio.h>
    
    extern struct reqwest* reqwest_send(const char* url);
    extern int reqwest_is_complete(struct reqwest* reqwest);
    extern const char* reqwest_get_body(struct reqwest* reqwest);
    extern void reqwest_free_body(const char* body);
    extern void reqwest_free(struct reqwest* reqwest);
    
    int main() {
        struct reqwest* a = reqwest_send("https://www.example.com");
    
        while (!reqwest_is_complete(a)) {
            printf("Waiting for fetch to complete...\n");
            sleep(1);
        }
    
        const char* resulta = reqwest_get_body(a);
        if (resulta != NULL) {
            printf("Fetched content: %s\n", resulta);
            reqwest_free_body(resulta);
        } else {
            printf("Failed to fetch content.\n");
        }
    
        reqwest_free(a);
    
        return 0;
    }

---

### Post 117
**r/rust** · score=9 · comments=2 · upvote_ratio=0.80 · age=874d · [permalink](https://reddit.com/r/rust/comments/18yb99a/question_async_rust_selecting_inputs_vs_merging/)

**[Question] Async Rust: Selecting Inputs vs. Merging Channels??**

I'm working on a project where the runner is influenced by three asynchronous inputs; following is simplified example to the current status.

1. A channel receiving messages frequently.
2. A channel receiving messages infrequently.
3. A oneshot channel signaling an exit.

I've considered two approaches for managing these inputs:

* The first approach involves selecting among the three inputs. Each time the loop runs, a new future is created, which could lead to significant overhead. This is especially true if registering a future/waker is costly, as we're discarding two-thirds of the futures each time. There might be a way to utilize a mutable reference to a future and reuse it across multiple loops, but I'm struggling with `Pin`/`Unpin` errors when I try this.
* The second approach combines the three inputs into a single channel. It requires creating three tasks to forward messages to this unified channel. This method seems to generate the exact number of needed futures and might avoid unnecessary polling by the executor, thus reducing the creation of redundant future objects. However, this means creating multiple tasks for each input type, and I'm unsure how this overhead compares to the first approach.

I'm seeking advice on these approaches. Also, I wonder if using an 'actor' and channel-based design is fundamentally flawed. I'm not entirely confident if I'm approaching this correctly and would appreciate any guidance or insights.

***Example Code:***

    use tokio::sync::*;
    
    enum MyFrequentDirective {
        A,
        B
    }
    
    enum MyInfrequentDirective {
        A,
        B
    }
    
    // === METHOD 1
    
    async fn select_runner(
        mut rx_frequent: mpsc::Receiver<MyFrequentDirective>,
        mut rx_infrequent: mpsc::ReceiveR<MyInfrequentDirective>,
        mut rx_signal_exit: oneshot::Receiver<()>,
    ) {
        loop {
            tokio::select! {
                _ = &mut rx_signal_exit => {
                    break;
                }
                
                msg = rx_frequent.recv() => {
                    (msg); // do something 
                }
                
                msg = rx_infrequent.recv() => {
                    (msg); // do something 
                }
            }
        }
    }
    
    // === METHOD 2
    
    enum MergedDirective {
        Frequent(MyFrequentDirective),
        Sparse(MyInfrequentDirective),
        Exit
    }
    
    async fn merged_forward_runner(
        mut rx_frequent: mpsc::Receiver<MyFrequentDirective>,
        mut rx_infrequent: mpsc::ReceiveR<MyInfrequentDirective>,
        mut rx_signal_exit: oneshot::Receiver<()>,
    ) {
        let mut (tx, mut rx) = mpsc::unbounded_channel::<MergedDirective>();
        
        tokio::spawn({
            let tx = tx.clone();
            async move {
                while let Some(msg) = rx_frequent.recv().await {
                    tx.send(MergedDirective::Frequent(msg)).unwrap();
                }
            }
        })
        
        tokio::spawn({
            let tx = tx.clone();
            async move {
                while let Some(msg) = rx_infrequent.recv().await {
                    tx.send(MergedDirective::Sparse(msg)).unwrap();
                }
            }
        })
        
        tokio::spawn({
            let tx = tx.clone();
            async move {
                rx_signal_exit.await;
                tx.send(MergedDirective::Exit).unwrap();
            }
        })
        
        while let Some(msg) = rx.recv().await {
            match msg { // Will not involve any unnecessary future creation
               ...
            }
        }
    }

---

### Post 118
**r/learnrust** · score=9 · comments=9 · upvote_ratio=0.91 · age=790d · [permalink](https://reddit.com/r/learnrust/comments/1bq2enb/too_many_open_files/)

**Too many open files**

Hey there ! This question is probably more networking/linux question then rust but here we go.  
I've been messing around with tokio. Nothing fancy,a simple server that serves a file over tcp. It worked nicely until i tried to create >100 connections.   
Here's how my accept loop looks like.  
loop {  
let frames = frames.clone();  
let (mut stream, addr) = listener.accept().await?;  
tokio::spawn(async move { .... //fo dtuff with stream} )  
}  
I assume each socket counts as a filedescriptor and linux has a cap on how many files one can open.  I'd like to know how production ready servers get around this limitation. Do they just reject any connection until one of the tcp connections closes?  
 

---

### Post 119
**r/rust_gamedev** · score=9 · comments=18 · upvote_ratio=0.80 · age=280d · [permalink](https://reddit.com/r/rust_gamedev/comments/1mvnscp/gamedev_patterns_in_rust_and_how_i_learned_to/)

**Gamedev patterns in Rust and how I learned to love the singleton**

Forgive my ramblings as I try to put into words an issue I have been experiencing in Rust gamedev for a while and only now I feel like I understand it enough to put it into words.

Conventional wisdom recommends structuring your game around a main loop: input, update, render. Another rule is: don't block the UI thread. Game frameworks and engine in Rust seem to build around these best practices. A very common pattern is to define a game state object and provide an update function (often through a trait). The game loop or finer controls over the execution are generally handled by the engine and not exposed to the user.

I have been using Rust for my game projects---mostly simple turn-based games. I have found that my preference with reguards to the architecture of these kind of games is quite different from the conventional one described above: since the game is turn-based, the game state is not supposed to change without user input, so I am fine blocking the UI and drawing multiple "frames" before polling for the next input. Also, the state update function does not update the state by a delta-time, but by a full turn. This means that many events can happen during a single state update and I would like to render them as they happen.

All of those patterns require direct access to the UI/rendering primitives, which is only achievable if they are exposed through what is essentially a singleton. Think about `stdout` and how it can be accessed and used to modify the terminal from anywhere in the codebase.

This seems to be essentially treated as an anti-pattern by the main Rust engines/frameworks, which effectively prevent its application. The closest I have found in Rust is macroquad, though it unfortunately uses async to render the screen which makes things more complicated. This is not the case for other languages though: notably, SDL seems to give direct and unrestrained access to the graphics pipeline. I think there are legitimate use-cases for this.

So I guess my questions are:

* Am I completely wrong about game architecture and should I rethink my approach?
* Am I correct that the Rust ecosystem tends to favour "ready packaged" solutions that do not allow direct access to the backend?
* Are there engines/frameworks I am not familiar with that satisfy my requisites (other than the SDL Rust bindings)?

I am sorry if all this is a bit rambly. I appreciate all the hard work behing the Rust gamedev ecosystem, though I often find myself fighting these tools rather than embracing them.

---

### Post 120
**r/rust_gamedev** · score=9 · comments=5 · upvote_ratio=1.00 · age=510d · [permalink](https://reddit.com/r/rust_gamedev/comments/1hrq6di/profiler_for_game_engine/)

**Profiler for game engine**

Hello rust game developers and happy new year!  
I'm here asking what profiler you suggest to be incorporated in my little 2Dgame engine or any resource on the topic, maybe to code it from scratch, if it makes any sense.  
  
Game engine is still in an embryonic stage but I still would like to monitor how performance impactfull are the features I add. It's based on wgpu and winit and it basically has two infinite async loops, one for rendering and one for logic/physics/input/ui etc. etc.  
  
I know nothing about profiling, the dedicated page on rust performance book didn't help and the ones I casually lurked (criterion, divan) look more a benchmark for functions rather then profilers.

---

### Post 121
**r/rust_gamedev** · score=9 · comments=5 · upvote_ratio=0.92 · age=2982d · [permalink](https://reddit.com/r/rust_gamedev/comments/87rnon/looking_for_some_advice_or_material_on_game/)

**Looking for some advice or material on game engine architecture.**

I realize there are multiple efforts to build a general purpose game engine in Rust, but what I'm looking into is way more specific: Essentially I want to build a client (more precisely I'm already working on it for a while now) for 3D virtual worlds.

Essentially a big component of this is a networking stack handling communication and data serialization and decoding. Now I want to build the actual viewer but I struggle how to organize the data between render thread, networking stack (lots of async in there), and client handler logic. I came across the `specs` crate which looks really nice, but I feel it does not really align with my use case either and I would need quite a bit of wrapping to match it with my code (essentially most objects have some kind of ID or UUID to identify it, and there does not seem any search functionality other than the u32 ids, so I would have to account outside for the UUID to id mappings because the networking stack receives messages and then has to find the component or entity somehow).

I am mostly wondering how to manage the data that is written by the networking thread so the render thread can render it. I expect lots of data and might even need disk swapping for some of it (e.g. terrain data of far away locations). I feel an ECS may not be quite right, or I am at least struggling to fit it to the problem. The other idea does not make me happy either, consisting in a hierarchy of structs where there are locks in each layer of the hierarchy and atomic `version_id` which are updated every time one of the values or a value of a (recursive) child is updated. This is mostly painful to maintain.

In any case I'd be glad to hear any thoughts. I'd also be glad about pointers to material covering this, even if it is not Rust specific.

---

### Post 122
**r/rust** · score=8 · comments=2 · upvote_ratio=0.79 · age=610d · [permalink](https://reddit.com/r/rust/comments/1fo8fvk/how_to_communicate_when_running_async_tasks_off/)

**How to communicate when running async tasks off the main thread (Slint + Tokio)?**

Hi! I'm new to async Rust, currently writing a GUI app using [Slint](https://slint.dev/). The app allows the user to run actions that are usually IO-heavy (downloading or processing lots of files in parallel) and occasionally CPU-heavy: file processing may take a second or two, but most of the time it's instantaneous.

Slint must "own" the main thread to work, so my idea is to start a Tokio runtime in a separate thread and communicate between it and Slint using `mpsc`. I also use [TaskTracker](https://docs.rs/tokio-util/latest/tokio_util/task/task_tracker/struct.TaskTracker.html) to ensure that all tasks finish before existing the program. My code looks roughly like this (sorry it's a bit long, but I hope it illustrates the point):

    use std::{sync::{Arc, Mutex}, time::Duration};
    use tokio_util::task::TaskTracker;

    slint::include_modules!();

    enum Message {
        LoadStuff,
        Finish,
    }

    fn main() -> Result<(), slint::PlatformError> {
        let main_window = MainWindow::new()?;
        let ui_handle = Arc::new(Mutex::new(main_window.as_weak()));

        let (sender, receiver) = tokio::sync::mpsc::channel::<Message>(100);

        let sender_for_test_button_click = sender.clone();
        main_window.on_test_button_click(move || {
            sender_for_test_button_click
                .blocking_send(Message::LoadStuff)
                .unwrap();
        });
        
        ...many more such callbacks for buttons...

        let tokio_thread = std::thread::spawn(move || {
            let mut rec = receiver;
            let runtime = tokio::runtime::Runtime::new().unwrap();
            runtime.block_on(async {
                let tasks = TaskTracker::new();

                loop {
                    let Some(msg) = rec.recv().await else {
                        break;
                    };

                    match msg {
                        Message::LoadStuff => {
                            let local_ui_handle = Arc::clone(&ui);

                            tasks.spawn(async move {
                                local_ui_handle
                                    .lock()
                                    .unwrap()
                                    .upgrade_in_event_loop(|wnd| {
                                        wnd.set_current_text("Loading...".into());
                                    })
                                    .unwrap();

                                tokio::time::sleep(Duration::from_secs(2)).await;
                                
                                local_ui_handle
                                    .lock()
                                    .unwrap()
                                    .upgrade_in_event_loop(|wnd| {
                                        wnd.set_current_text("Success!".into());
                                    })
                                    .unwrap();
                            });
                        }

                        Message::Finish => break,
                    }

                    tasks.close();
                    tasks.wait().await;
                }
            });
        });

        main_window.run()?;
        sender.blocking_send(Message::Finish).unwrap();
        tokio_thread.join().unwrap();

        Ok(())
    }

My main concerns are:

- It's verbose, I need to assign a clone of `sender` to a new variable to move it to every callback I define, for dozens of buttons. I also want cancellation, which may introduce more verbosity in the future.
- Directly accessing the UI and manipulating it from a Tokio thread seems a bit hacky with a mutex and all the unwraps. Would another channel for tokio-to-main-thread communication work better?
- There seems to be a bug with async task handling: if I press the button lots of times, the tasks seem to execute sequentially, though I would expect `TasksTracker::spawn` to run them concurrently.

I would appreciate any advice on better ways to structure this! To reiterate, the main thread must "belong" to Slint, I want to run a multithreaded Tokio runtime on the remaining threads, and I want to issue actions both from the UI (start async operations) and from the async tasks (update progress, report errors, etc).

---

### Post 123
**r/learnrust** · score=8 · comments=0 · upvote_ratio=0.90 · age=274d · [permalink](https://reddit.com/r/learnrust/comments/1n0pmkx/feedback_toy_api_gateway_to_learn_async_rust_and/)

**Feedback: Toy API Gateway to learn async Rust and networking**

I’ve been diving deeper into async Rust and networking and decided to build a toy API Gateway as a learning project. I used hyper, tokio, and rustls.

Current features:
• Basic request forwarding (path based matching)
• TLS termination (via rustls)
• Simple static config (yaml)
• Middleware support (rate limiting, logging)

Next steps I want to explore:
• Better error handling
• Observability & metrics
• Health checks
• Performance tuning

What I’d love feedback on:

Do async patterns used look idiomatic and efficient?

Are there better ways I could structure the middleware system (tried awesome tower crate but I was having issues making it composable per route so modeled it like reqwest-middleware crate)?

Any general suggestions on architecture or improvements.

Repo: 👉 https://github.com/ajju10/portiq

Thanks in advance — I’d really appreciate any feedback or suggestions.

---

### Post 124
**r/learnrust** · score=8 · comments=0 · upvote_ratio=1.00 · age=434d · [permalink](https://reddit.com/r/learnrust/comments/1jf8wj9/i_rewrote_sublist3r_in_rust_to_learn_asyncawait/)

**I rewrote Sublist3r in Rust to learn async/await and Tokio**

Hi everyone,

This is a project I made to apply the knowledge I learned about Rust async/await and Tokio. It's a minimal rewrite of Sublist3r (a subdomain enumeration tool).

https://preview.redd.it/hmgc0v99wqpe1.png?width=601&format=png&auto=webp&s=ce13b7a1c9dd770141fef3292c34aec304ca06e6

You can check it out here: [https://github.com/nt54hamnghi/sublist3r-rs](https://github.com/nt54hamnghi/sublist3r-rs)

I'd love to hear any feedback or suggestions for improvement ([particularly on trait design](https://github.com/nt54hamnghi/sublist3r-rs/blob/b176fd737e0923ac71f0becf1f93f435a522e123/src/enumerate/mod.rs#L79))!

Thanks for checking it out.

---

### Post 125
**r/learnrust** · score=8 · comments=6 · upvote_ratio=0.91 · age=1486d · [permalink](https://reddit.com/r/learnrust/comments/ugpvex/async_rust_and_what_to_expect/)

**Async Rust and what to expect**

So I'm still fairly new to Rust, I've worked on some projects but all of them were sync. 

I've been hearing some opinions on async Rust and I wanted to see what the general consensus was - is it really more complicated and less ergonomic than the rest of the language, or am I just hearing a vocal minority?

Rust is an extremely elegant language in my opinion so wanted to hear more about this aspect.

I have played around with `tokio` and such a bit and apart from cases of `.x().await?.y().await?` which aren't a huge issue but are a bit less clean, I haven't seen anything to indicate an issue.

I'm aware of async traits not being stable but there are workarounds.

What do you think?

Thanks!

---

### Post 126
**r/learnrust** · score=8 · comments=8 · upvote_ratio=0.91 · age=441d · [permalink](https://reddit.com/r/learnrust/comments/1ja1a2z/why_isnt_asyncfn_dyncompatible/)

**Why isn't AsyncFn dyn-compatible?**

It took me a few hours to figure out how to store a pointer to an AsyncFn in a struct. I got tripped up because AsyncFn isn't dyn-compatible, but most of the errors related to that were sending me in a different direction. Here's the code that does work.

    struct SomeStruct<T: AsyncFn(String) -> String + 'static> {
        the_thing: &'static T
    }
    
    impl<T: AsyncFn(String) -> String> SomeStruct<T> {
        fn new(the_thing: &'static T) -> Self {
            Self { the_thing }
        }
        async fn do_the_thing(&self) {
            println!("{}", (self.the_thing)("Hello world!".to_string()).await)
        }
    }
    
    async fn my_thing(i: String) -> String {
        i.clone()
    }
    
    #[tokio::main]
    async fn main() {
        let my_struct = SomeStruct::new(&my_thing);
        my_struct.do_the_thing().await;
    }

Here's the playground: [https://play.rust-lang.org/?version=stable&mode=debug&edition=2024&gist=04dd04eee5068e1ec62eb88ae3331223](https://play.rust-lang.org/?version=stable&mode=debug&edition=2024&gist=04dd04eee5068e1ec62eb88ae3331223)

Why shouldn't I be able to mutate the\_thing? I expected to be able to do something more like this:

    struct SomeStruct {  
        the_thing: &async fn(String) -> String,  
    }

---

### Post 127
**r/learnrust** · score=8 · comments=0 · upvote_ratio=1.00 · age=406d · [permalink](https://reddit.com/r/learnrust/comments/1k0pa63/how_do_you_extract_absolute_storage_performance/)

**How do you extract absolute storage performance in Rust at least with zero overhead?**

This is a duplicate post from r/rust 

  
Hey fellow Rustaceans,

I'm exploring methods to accurately extract performance metrics (like throughput, IOPs, etc) from storage devices at the filesystem level—with as close to native performance as possible on Windows, MacOS, Linux, Android and iOS. My goal is to avoid any added overhead from abstraction layers on multiple platforms.

A few questions:

* Would bypassing caching from OS (buffering) and performing direct IO give me a good representation of how my storage drive would work if stressed?
* How should I structure the I/O routines to minimize syscall overhead while still getting precise measurements? Or is this not representing a typical load on a storage device?
* Should I go with an async model (e.g., using Tokio) to handle concurrency, or are native threads preferable when aiming for pure performance extraction?
* Would using Win32 apis(or specific apis) to create files and writing to them give me better metrics or a better representation?

---

### Post 128
**r/rust** · score=7 · comments=5 · upvote_ratio=0.82 · age=98d · [permalink](https://reddit.com/r/rust/comments/1r7zf69/perf_issues_synchronous_code_on_async_tokio_tasks/)

**perf issues: Synchronous code on async Tokio tasks**

Hey fellow Rust engineers!

  
I again hit an issue where I accidentally introduced too much synchronous CPU - time consuming code in Tokio async task. I already previously wrote a Reddit war story about these problems at: [https://www.reddit.com/r/rust/comments/1o1ndvk/hidden\_performance\_killers\_in\_axum\_tokio\_diesel/](https://www.reddit.com/r/rust/comments/1o1ndvk/hidden_performance_killers_in_axum_tokio_diesel/)

This time it accidentally happened after refactoring AutoExplore agent runtime routine. Okay this time it did not cause as much hassle as the first time, because I already immediately noticed similar symptoms in the Streaming view, however it made me wonder do we have some tooling available that could alert about too time consuming synchronous code on asynchronous paths? 

  
Maybe the tool could be used in debug mode only? It's difficult to draw a line when something is too expensive until symptoms appear in production.

---

### Post 129
**r/learnrust** · score=7 · comments=3 · upvote_ratio=0.82 · age=286d · [permalink](https://reddit.com/r/learnrust/comments/1mpr9cr/beginnerfriendly_rust_project_process_network/)

**Beginner-friendly Rust project: Process & Network Monitor with async Tokio — looking for contributors**

If you’ve been looking for a beginner-friendly Rust project to contribute to, this might be a good fit.

I’ve been building a small Rust application that now includes:

**1. Process Monitoring**

* Detects processes consuming more CPU or memory than a specified threshold.
* Identifies potentially malicious processes by matching against a known malicious process list.
* Alerts the user through console warnings.

**2. Network Monitoring**

* Monitors network traffic for potential SYN floods, DDoS, and UDP flood attacks.
* Provides detailed network statistics every *n* seconds (configurable).
* Fully asynchronous implementation using Tokio.

The codebase is kept simple so it’s easy for beginners to navigate, but still introduces useful concepts like async programming, system monitoring, and networking. There are several open “good first issues” that don’t require deep Rust expertise, but still give you real-world experience.

Repository link: [https://github.com/Matrx123/file\_watcher/issues?q=state%3Aopen%20label%3A%22good%20first%20issue%22](https://github.com/Matrx123/file_watcher/issues?q=state%3Aopen%20label%3A%22good%20first%20issue%22)

If you’re looking to make your first Rust PR on a practical project, fork the repo, explore the code, and try tackling an issue.

Thank you for your time and i hope i was not rude 😊

---

### Post 130
**r/learnrust** · score=7 · comments=9 · upvote_ratio=0.89 · age=1099d · [permalink](https://reddit.com/r/learnrust/comments/13qwvhd/threads_or_async/)

**Threads or async?**

I'm in the following scenario; as part of a larger application, I need to (indefinitely) listen to incoming UDP packets on a few (4) ports. For each port, I would like to run a thread which does some minor processing on the received data as soon as it comes available, after which it pushes this data into a buffer. It is important for my application that this processing happens quickly (< 0.5 ms after receiving the message) when the data comes available. A 'reader thread' periodically empties the buffer with the processed data and then performs a large amount of work. During this work, the IO threads should still be receiving and processing data.

I am learning rust since only recently. Coming from a background in C++, the first obvious solution here would be to use different threads, protecting the shared buffer with a mutex. However, many sources online seem to suggest async as a solution, particularly for IO.  I would prefer to use async, as I can then use more threads in the remainder of the application. However, some of the details to how to implement this are not yet clear to me.

A few questions:

1. How can I spawn 'indefinite' async tasks (using e.g. tokio)? All examples I have seen so far are more along the lines of 'database requests' which are functions which actually exit.
2. Is there a mechanism to cancel async tasks?
3. Using Async, how would the 'reader thread' periodically empty the buffer of the  IO  threads? I struggled to come up with a way to do so.
4. Will threads or async be more performant in this case?

I've also thought about a model where the 'reader thread' stops the async tasks to obtain the buffers and immediately relaunches them, but I do not know how the 'reader thread' could quickly signal the IO threads to stop once it wants to read the buffers, without losing incoming packets.

Any suggestions or small code examples are more than welcome.

---

### Post 131
**r/learnrust** · score=7 · comments=4 · upvote_ratio=0.89 · age=1591d · [permalink](https://reddit.com/r/learnrust/comments/s67f7j/help_me_convert_sync_code_to_async/)

**Help me convert sync code to async**

I'm trying to convert some simple code to async, and I'm hitting more roadblocks that I initially expected. The code below goes through a given folder, and returns all \*.txt files as PathBufs:

    fn parse_files(dir: &Path) -> Vec<Result<PathBuf, String>> {
        let files = std::fs::read_dir(dir).unwrap();
        files.filter_map(|maybe_entry| {
            match maybe_entry {
                Ok(f) => match f.metadata() {
                    Ok(meta) => {
                        if meta.is_file() && f.path().ends_with(".txt") {
                            return Some(Ok(f.path()));
                        }
                        None
                    },
                    Err(e) => {
                        let path = f.path();
                        Some(Err(format!("Cannot read metadata of {} because: ${e}", path.display())))
                    }
                }
                Err(e) => Some(Err(format!("Read error on unknown file: {e}")))
            }
        }).collect()
    }


Works great. Now I tried converting this to async, I added the following to my Cargo.toml:

    tokio = { version = "1", features = ["full"] }
    tokio-stream = { version = "0.1.8", features = ["fs"] }
    futures = "*"

I wanted to use tokio, since it seems to be the most popular, and the framework I want to use later
(actix) seems to use that as well. I figured I need tokio-stream since that seems to be the one
containing the fs related utilities, but correct me if I'm wrong. I have no idea if I need futures,
please correct me if I don't need that.

I initially stumbled at this point:

    async fn async_parse_files(dir: &Path) -> Vec<Result<PathBuf, String>> {
        let files = tokio::fs::read_dir(dir).await.unwrap();
        let stream = tokio_stream::wrappers::ReadDirStream::new(files);
        stream.filter_map(stream, |maybe_entry| {
            match maybe_entry {
                Ok(f) => {
                    match f.metadata() { // I cannot match on this
                    }
                },
                Err(e) => Some(Err(format!("Read error on unknown file: {e}")))
            }
        }).collect().await
    }

The error I get here is:

    error[E0004]: non-exhaustive patterns: type `impl Future<Output = Result<Metadata, std::io::Error>>` is non-empty
    --> src/main.rs:32:23

Maybe this is where I went down the wrong path, but I assumed that the problem here is that I'm trying to match on a future, and not the result of a future, so I tried await on it:


    match f.metadata().await { // I cannot match on this
    }

But this complains that:

    29 |     tokio_stream::StreamExt::filter_map(stream, |maybe_entry| {
    |                                                 ------------- this is not `async`
    ...
    32 |                 match f.metadata().await {
    |                       ^^^^^^^^^^^^^^^^^^ only allowed inside `async` functions and blocks

Okay, this is fair, let me change that:


    tokio_stream::StreamExt::filter_map(stream, |maybe_entry| async {
        match maybe_entry {
            Ok(f) => {
                match f.metadata().await {
                    Ok(meta) => {
                        if meta.is_file() && f.path().ends_with(".txt") {
                            return Some(Ok(f.path()));
                        }
                        return None
                    },
                    Err(e) => {
                        let path = f.path();
                        Some(Err(format!("Cannot read metadata of {} because: ${e}", path.display())))
                    }
                }
            },
            Err(e) => Some(Err(format!("Read error on unknown file: {e}")))
        }
    }).collect().await

This results in:

    error[E0308]: mismatched types
    --> src/main.rs:29:63
    |
    29 |       tokio_stream::StreamExt::filter_map(stream, |maybe_entry| async {
    |  _______________________________________________________________^
    30 | |         match maybe_entry {
    31 | |             Ok(f) => {
    32 | |                 match f.metadata().await {
    ...  |
    46 | |         }
    47 | |     }).collect().await
    | |_____^ expected enum `Option`, found opaque type
    |
    ::: /home/myuser/.rustup/toolchains/stable-x86_64-unknown-linux-gnu/lib/rustlib/src/rust/library/core/src/future/mod.rs:61:43
    |
    61 |   pub const fn from_generator<T>(gen: T) -> impl Future<Output = T::Return>
    |                                             ------------------------------- the found opaque type
    |
    = note:     expected enum `Option<_>`
            found opaque type `impl Future<Output = [async output]>`
    help: try wrapping the expression in `Some`
    |
    29 ~     tokio_stream::StreamExt::filter_map(stream, |maybe_entry| Some(async {
    30 |         match maybe_entry {
    31 |             Ok(f) => {
    32 |                 match f.metadata().await {
    33 |                     Ok(meta) => {
    34 |                         if meta.is_file() && f.path().ends_with(".txt") {
    ...

    For more information about this error, try `rustc --explain E0308`.

And now I'm completely lost. First, I have no idea what does the "found opaque type" means. Second, the recommendation from the compilar to wrap the closure into Some() looks really really wrong, I wonder, how did it even come to such a wrong suggestion?

I have a hunch that the error has to do something with me trying to use async inside a filter_map, which is only prepared to accept sync fns, but then I'd think that would be quite straightforward for the compiler to complain about?

If my hunch is right, what would be the correct way of using filter_map (and all the other combinators) with async functions)?

This is my first time using async rust, and it's like a completely opposite experience to sync rust, when it comes to error messages. Previously, the compiler gave really accurate descriptions of what the problems, with async it feels like it's completely bogus, and I have to guess what/where the problem is. Is this normal? Would it be better to wait for async to stabilize more, or does it get better after you are used to the common pitfalls? I'm not even in Pin/Unpin/!Pin/!Unpin territory and I'm already worried.

---

### Post 132
**r/rust_gamedev** · score=7 · comments=0 · upvote_ratio=0.82 · age=819d · [permalink](https://reddit.com/r/rust_gamedev/comments/1b2m00t/dyon_a_scripting_language_written_in_rust_gets/)

**Dyon - a scripting language written in Rust - gets support for async co-routines**

(no body — link/image post)

---

### Post 133
**r/rust** · score=6 · comments=11 · upvote_ratio=0.80 · age=1141d · [permalink](https://reddit.com/r/rust/comments/12jzrcn/am_i_using_async_rust_correctly_along_with/)

**Am I using async rust correctly along with blocking rust?**

Hi all, 

I'm learning rust, while migrating a [small search engine server](https://github.com/soasada/tantivy_search) written in golang to rust with [tantivy](https://github.com/quickwit-oss/tantivy) and axum. It's for an e-learning site to index questions and people.

I'm trying to follow the "tokio way", which is not block the runtime, but I'm a little bit confused about when to use `await` and when to use `spawn_blocking`.

Everything in tantivy could be a blocking operation: add/delete/commit documents to the index and searches. I'm following the [excellent actor example from Alice Ryhl's blog post](https://ryhl.io/blog/actors-with-tokio/) and her rule of thumb about blocking operations: `no more than 10 to 100 microseconds between each .await`. 

For add/delete/commit documents I don't care about whether they are successfully added/deleted/committed or not, so I'm using `spawn_blocking` without `awaiting` for the spawned task. The flow is:

HTTP request -> Send message to index actor -> Spawn a blocking task to do the work

But for searches is different I do want the result of the `spawn_blocking` task, the flow is:

HTTP request -> Spawn a blocking task to search documents by user submitted query -> await for it

Now the question is, Am I blocking the runtime here? 

The HTTP request handling happens in the async tokio runtime but the actual search in the index happens in a blocking task in a separate thread pool that tokio has, but then I'm awaiting for it to finish. Am I blocking the async tokio runtime? which in the end will affect to the handling of new requests to the server?

---

### Post 134
**r/learnrust** · score=6 · comments=4 · upvote_ratio=1.00 · age=1283d · [permalink](https://reddit.com/r/learnrust/comments/z17xib/question_how_does_tokio_allow_an_async_main/)

**Question: How does Tokio allow an async main?**

As the title says. I've looked into its source code, but got lost fairly easily when trying to understand how it provides an async main method. To my knowledge, Tokio is a 3rd-party library, which means it has to leverage the provided bedrock of Rust like everybody else. This means the authors of Rust must have had an implementation in mind for how to resolve asynchronous actions at the top-level of the application before Tokio, and Tokio is likely abstracting just such a method.

So I guess I have two questions:

* How are you supposed to await an asynchronous result in Rust (natively)?
* How does Tokio implement an async main?

---

### Post 135
**r/learnrust** · score=6 · comments=3 · upvote_ratio=0.88 · age=141d · [permalink](https://reddit.com/r/learnrust/comments/1q5vq7y/avoiding_string_clones_in_retry_loops_grpc_tonic/)

**Avoiding String clones in retry loops (gRPC / tonic) – how do you handle moved values cleanly?**

I’m writing a small retry wrapper around a `tonic` gRPC call and I keep running into the classic Rust issue of **moved values inside a loop**.

```rs
pub async fn write\_dm\_with\_retry(
&mut self,
project\_id: String,
conversation\_id: String,
sender\_id: String,
receiver\_id: String,
message\_content: String,
message\_id: uuid::Uuid,
timestamp: i64,
max\_retries: u32,
) -> Result<tonic::Response<WriteDmResponse>, tonic::Status> {

let mut attempts = 0;
let mut last\_error = None;

while attempts <= max\_retries {
let request = tonic::Request::new(WriteDmRequest {
project\_id,
conversation\_id,
sender\_id,
receiver\_id,
message: message\_content.clone(),
message\_id: message\_id.to\_string(),
timestamp,
});

match self.chat\_service\_client.write\_dm(request).await {
Ok(resp) => return Ok(resp),
Err(e) => {
attempts += 1;
last\_error = Some(e);
tokio::time::sleep(std::time::Duration::from\_millis(100 \* attempts as u64)).await;
}
}
}
Err(last\_error.unwrap())
}
```


```
use of moved value: \\conversation\_id\`\`
value moved here, in previous iteration of loop
move occurs because \\String\` does not implement Copy\`
help: consider cloning the value if the performance cost is acceptable
```

---

### Post 136
**r/learnrust** · score=6 · comments=11 · upvote_ratio=0.88 · age=632d · [permalink](https://reddit.com/r/learnrust/comments/1f79dv2/can_threading_be_used_with_dioxus/)

**Can threading be used with Dioxus?**

In Dioxus, so far, is it possible to use thread in the main function?

    fn main() {
        let handle = thread::spawn(move || {
            let runtime = tokio::runtime::Builder::new_current_thread().enable_all()
                                                                       .build()
                                                                       .unwrap();
            runtime.block_on(async {
                loop {
                    // data that will always update
                    tokio::time::sleep(tokio::time::Duration::from_secs(1)).await;
                    *COUNTER_SINCE_APP_STARTED.lock().unwrap() += 1;
                }
            });
        });
        // Init logger
        dioxus_logger::init(tracing::Level::INFO).expect("failed to init logger");
        tracing::info!("starting app");
        launch(App);
    }

but I get the error below in the browser. I don't know how the browser knows about something running in main.

    cag_bg.wasm:0x3b89ac Uncaught (in promise) RuntimeError: unreachable
        at cag-abda5ffaac800ca4.wasm.__rust_start_panic (cag_bg.wasm:0x3b89ac)
        at cag-abda5ffaac800ca4.wasm.rust_panic (cag_bg.wasm:0x3b3db0)
        at cag-abda5ffaac800ca4.wasm.std::panicking::rust_panic_with_hook::h47bd3d747ed79dc3 (cag_bg.wasm:0x2b5f3e)
        at cag-abda5ffaac800ca4.wasm.std::panicking::begin_panic_handler::{{closure}}::hec06b0d4affd51e6 (cag_bg.wasm:0x306646)
        at cag-abda5ffaac800ca4.wasm.std::sys_common::backtrace::__rust_end_short_backtrace::h36214b32c979e4c1 (cag_bg.wasm:0x3b7da4)
        at cag-abda5ffaac800ca4.wasm.rust_begin_unwind (cag_bg.wasm:0x38e586)
        at cag-abda5ffaac800ca4.wasm.core::panicking::panic_fmt::hb859252f4b513814 (cag_bg.wasm:0x3929e6)
        at cag-abda5ffaac800ca4.wasm.core::result::unwrap_failed::h9c8291f73d3ee71a (cag_bg.wasm:0x331c2b)
        at cag-abda5ffaac800ca4.wasm.std::thread::spawn::h367185255f8bba92 (cag_bg.wasm:0x23c5ad)
        at cag-abda5ffaac800ca4.wasm.cag::main::h593a052a290aa3ad (cag_bg.wasm:0x124443)

---

### Post 137
**r/learnrust** · score=6 · comments=11 · upvote_ratio=1.00 · age=1332d · [permalink](https://reddit.com/r/learnrust/comments/xuh9t4/please_help_me_figure_out_why_my_code_is_much/)

**Please help me figure out why my code is much slower than its python equivalent!**

Hi all, I am learning rust and tried to implement one of the scripts I had in python with rust. To my surprise, the python script ran far faster. 

This is a simple script which hits an end point repeatedly to get all the items in a particular table until no more items are present. Here's my code:  


    use std::time::Instant;
    
    use anyhow::Ok;
    use serde_json::{json, Value};
    
    async fn fetch_all_items() -> anyhow::Result<Vec<String>> {
        let url = "https://<remote_host>/graphql/";
        let query = r#"
        query Items ($first: Int, $channel: String!, $after: String) {
            items (first: $first, channel: $channel, after: $after) {
                pageInfo{
                    hasNextPage
                    endCursor
                }
                edges {
                    node {
                        id
                    }
                }
            }
        }
        "#;
        let mut body = json!({
            "query": query,
            "variables": {
                "first": 100,
                "channel": "default",
                "after": null
            }
        });
        let mut items: Vec<String> = Vec::new();
        let client = reqwest::Client::new();
        let mut time_spent_on_serialization = 0;
        let mut time_spent_on_network = 0;
        loop {
            let start = Instant::now();
            let resp: Value = client.post(url).json(&body).send().await?.json().await?;
            time_spent_on_network += start.elapsed().as_millis();
            let data = &resp["data"]["items"];
            let start = Instant::now();
            let mut ids_: Vec<_> = data["edges"]
                .as_array()
                .unwrap()
                .iter()
                .map(|node| node["node"]["id"].as_str().unwrap())
                .map(|id| String::from(id))
                .collect();
            items.append(&mut ids_);
            time_spent_on_serialization += start.elapsed().as_micros();
            if !data["pageInfo"]["hasNextPage"].as_bool().unwrap() {
                break;
            }
            let after = data["pageInfo"]["endCursor"].to_owned();
            body["variables"]["after"] = after;
        }
        println!(
            "Time spent on serialization: {} microseconds, Time spent on network: {} milliseconds",
            time_spent_on_serialization, time_spent_on_network
        );
        Ok(items)
    }
    
    #[tokio::main]
    async fn main() -> anyhow::Result<()> {
        for run in 0..10 {
            println!("run number: {run}");
            let start = Instant::now();
            let variants = fetch_all_items().await?;
            println!(
                "Fetched {} items, in {}",
                items.len(),
                start.elapsed().as_secs_f64()
            );
        }
        Ok(())
    }
    

And the response for it is  


    run number: 0
    Time spent on serialization: 2558 microseconds, Time spent on network: 19856 milliseconds
    Fetched 6684 items, in 19.902121708
    run number: 1
    Time spent on serialization: 3449 microseconds, Time spent on network: 17326 milliseconds
    Fetched 6684 items, in 17.371892666
    run number: 2
    Time spent on serialization: 1082 microseconds, Time spent on network: 17678 milliseconds
    Fetched 6684 items, in 17.717234625
    run number: 3
    Time spent on serialization: 1839 microseconds, Time spent on network: 18313 milliseconds
    Fetched 6684 items, in 18.35162175
    run number: 4
    Time spent on serialization: 2102 microseconds, Time spent on network: 17531 milliseconds
    Fetched 6684 items, in 17.578113541
    run number: 5
    Time spent on serialization: 1219 microseconds, Time spent on network: 18039 milliseconds
    Fetched 6684 items, in 18.077898375
    run number: 6
    Time spent on serialization: 796 microseconds, Time spent on network: 18427 milliseconds
    Fetched 6684 items, in 18.466141958
    run number: 7
    Time spent on serialization: 1739 microseconds, Time spent on network: 18282 milliseconds
    Fetched 6684 items, in 18.322309666
    run number: 8
    Time spent on serialization: 1701 microseconds, Time spent on network: 17922 milliseconds
    Fetched 6684 items, in 17.967294708
    run number: 9
    Time spent on serialization: 856 microseconds, Time spent on network: 21251 milliseconds
    Fetched 6684 items, in 21.286369916

For the same equivalent code in python, the time spent on network is generally in the order of 6000 - 8000 milli seconds, and time spent on extracting data out is is in the order of 1000 micro seconds. The python code uses \`aiohttp\` client, but it also makes these requests one after other without any parallelism.

So why is my python code almost double as fast as my rust code? Is Reqwest a slower library than aiohttp from python? Am I allocating too many things on heap or something like that? 

I am learning rust to eventually write a high performance server that might have to talk to other servers. Is rust suitable for writing high performance, high throughput, low latency servers or should i be looking into some other language for this?

TIA :)

PS: i used release version for testing.

EDIT: I figured it out. There's some unbehaviour behaviour going on with the server i was hitting. setting an authorization header lead to getting results faster. I have no idea how. But yay, no issue with rust.

---

### Post 138
**r/learnrust** · score=6 · comments=2 · upvote_ratio=1.00 · age=1140d · [permalink](https://reddit.com/r/learnrust/comments/12l1jgu/using_a_shared_async_db_connection_pool_in_diesel/)

**Using a shared async db connection pool in diesel?**

Hey there! I am a Rust newbie writing my first project in Rust, part of which is an Axum API, using Diesel to connect to a PostgreSQL database. Originally, I used a singular synchronous connection to interface with the database, but would like to add tokio async support and use a db connection pool instead to allow more than one request.

Currently, I have the following attempt using diesel-async with deadpool,

WARNING: Spaghetti code ahead!

```rust
// db.rs

use std::sync::Arc;

use deadpool::managed::Timeouts;
use diesel_async::pooled_connection::{deadpool::Pool, AsyncDieselConnectionManager};
use diesel_async::pg::AsyncPgConnection;
use tokio::sync::Mutex;

pub fn build_connection_pool() -> Pool<AsyncPgConnection> {
    let url = database_url_for_env();
    let manager = AsyncDieselConnectionManager::<AsyncPgConnection>::new(url);

    Pool::builder(manager)
        .build()
        .expect("Could not build connection pool")
}
```

```rust
// main.rs

mod db;

use std::sync::Arc;

use axum::{
    extract::State,
    response::IntoResponse,
    routing::get, 
    Router
};
use diesel_async::pg::AsyncPgConnection;
use diesel_async::pooled_connection::deadpool::Pool;
use tokio::sync::Mutex;

struct AppState {
    pub db_pool: Arc<Mutex<Pool<AsyncPgConnection>>>,
}

#[tokio::main]
async fn main() {
    let state = Arc::new(AppState {
        db_pool: Arc::new(Mutex::new(build_connection_pool())),
    })

    let app = Router::new()
        .route("/", get(handler))
        .with_state(Arc::new(state));

    // run app, etc.
}

async fn handler(State(state): State<Arc<AppState>>) -> impl IntoResponse {
    // Using the shared state, grab the async shared db pool
    // grab a connection from the db pool
    // do some query with the connection
}
```

To be honest, I am a bit lost using async, i.e. what of my shared state needs to be sync arcs and which need to be async, or if deadpool handles all async ops and so nothing needs to be async arcs.

Regardless, to expose the pool and grab the connection, I have the following guess: 

```rust
pub async fn run_query<F, T>(shared_pool: Arc<Mutex<DbPool>>, f: F) -> T
where
    F: FnOnce(&mut AsyncPgConnection) -> T
{
    let pool_mutex = Arc::clone(&shared_pool);
    let pool = pool_mutex.lock().await;
    let mut conn = (*pool)
        .timeout_get(&Timeouts::wait_millis(500))
        .await
        .unwrap(); //  realistically this would be mapped to an error instead, but for brevities sake, unwrapping here

    Ok(f(conn.as_mut()))
}
```

I use closures to avoid moving the shared pool, but this feels a bit convoluted, and seems like there should be some better way to do this. Open to any suggestions as I am still relatively new to this kind of thing.

Thanks in advance!

---

### Post 139
**r/learnrust** · score=6 · comments=7 · upvote_ratio=1.00 · age=1633d · [permalink](https://reddit.com/r/learnrust/comments/rak7ij/are_these_api_calls_concurrent_or_do_i_need_to/)

**Are these API calls concurrent or do I need to restructure my code to make use of async?**

Here's [a link to my code](https://github.com/pekasus/learn-rust/blob/main/test-concurrent/src/main.rs).

I'm trying to learn async/tokio by making concurrent calls to an API that fills a VecDeque with random values from a QRNG. Are these API requests async because I used `.await` at the end, or do I need to create an `async fn` and run that in the while loop?

Do I need to use something else from the tokio library to make these get requests concurrent?

TIA

---

### Post 140
**r/learnrust** · score=6 · comments=3 · upvote_ratio=0.81 · age=1434d · [permalink](https://reddit.com/r/learnrust/comments/vj489l/is_there_a_difference_between_async_closures_and/)

**Is there a difference between async closures and sync closures?**

    fn sum(x: &u8, y: &mut String)  {
     println!("x: {:?} y: {:?}", x, y);
    }
    
    fn main() {
        let numbers: [u8; 3] = [1, 2, 3];
        let n: u8 = 255;
        let mut y: String = "I dont have copy trait".to_string();
     
        sum(&n, &mut y);
    
        numbers.iter().for_each(move |num| {
            sum(num, &mut y);
        })
    }
    
    //Closures cannot return references to their environment
    //A mutable reference to a mutable reference can only use the lifetime of the outer reference (unlike with immutable references)
    
    //A closure is made up of two pieces:
    //-the state of the closure: a struct containing all the variables captured by the closure
    //-the logic of the closure: an implementation of the FnOnce, FnMut or Fn trait

https://play.rust-lang.org/?version=stable&mode=debug&edition=2021&gist=af58a68dbe07ef6103ccefbfaa401b24 

The above code works, however I'm trying to replicate the code in async and I get an error.

string does not have the copy trait as well as the error in the code below, I would like to understand why it gives me error instead of resorting to brute force trying to clone or copy what I do not understand.

async:

    pub async fn main(url: &str) {
        let (ws_stream, _response) = connect_async(url).await.expect("Failed to connect");
        let (mut write, read) = ws_stream.split();
    
        { 
        transmit(&mut write, "first_request").await;
        }
    
        read.enumerate().for_each(|(idx, message)| async move {
            let message = message.unwrap().to_string();
            println!("{}", message);
            if idx == 0 {
                let data = serde_json::from_str(&message).unwrap();
                let request = new_request(data);
                transmit(&mut write, &request.to_string()).await;
            }
        }).await;
    }
    
    //errors:
    //chrome.rs(48, 10): captured outer variable
    //chrome.rs(57, 31): captured by this `FnMut` closure
    //chrome.rs(57, 59): move out of `write` occurs here
    //chrome.rs(63, 27): move occurs because `write` has type //`futures::stream::SplitSink<tokio_tungstenite::WebSocketStream<tokio_tungstenite:://MaybeTlsStream<tokio::net::TcpStream>>, tokio_tungstenite::tungstenite::Message>`, //which does not implement the `Copy` trait
    //chrome.rs(63, 27): move occurs due to use in generator

---

### Post 141
**r/learnrust** · score=6 · comments=0 · upvote_ratio=1.00 · age=1257d · [permalink](https://reddit.com/r/learnrust/comments/znyiz1/tokio_tcpstream_mock_to_test_writeread_in_example/)

**Tokio, TcpStream mock to test write/read in example app**

Hello,

I am trying to make a chat app(backend side only) to learn some Rust, it has bare functionality (users can just send random messages, no parsing or anything).

Now I want to write tests. I could use TcpStream and connect to localhost in tests, but as a learning exercise I want to mock some functionality. I am not sure if my strategy should be to use lots of unsafe to have a MockStream(my own struct, defined below) and have 2 mut pointers (with unsafe casting, even though I havent tried), or if there is a better way in Rust I am not aware of, please show me!

Why I think I need 2 muts: I need something to put data on the read side of stream, so that the code can read from it and advance the reading forward in the buffer. Essentially simulate something is being sent to the socket(mutation of socket) and reading from socket.  Should I use UnsafeCell (never used, just read about it)? 

What I have right now:

I came as far as using generics with trait bounds so the function head I want to test looks like:

    async fn process_client<T, U>(
        ch: Arc<Channel>,
        read_stream: T,
        mut write_stream: U,
        id: i32,
    ) -> Result<(), ()>
    where
        T: AsyncRead + Unpin,
        U: AsyncWrite + Unpin,

Channel just holds a tokio::broadcast::Sender. I can use it as is in test.

This is the whole method but hopefully it shouldnt matter too much(?):

    let mut line = String::new();
        let mut reader = BufReader::new(read_stream);
        loop {
            let sender = ch.get_channel_sender();
            let mut receiver_from_ch_to_client = ch.subscribe();
            tokio::select! {
                res = reader.read_line(&mut line) => {
                    match res {
                        Ok(bytes) => {
                            if bytes == 0 {
                                println!("read 0 bytes :(");
                                return Ok(());
                            }
                            println!("received line {line}");
                            // error handling later
                            sender.send(Msg {txt: line.clone(), id});
                        }
                        Err(e) => {
                            eprintln!("oopz {e}");
                            return Ok(());
                        }
                    }
                }
                res = receiver_from_ch_to_client.recv() => {
                    match res {
                        Ok(msg) => {
                            if msg.id != id {
                                write_stream.write_all(msg.txt.as_bytes()).await;
                            }
                        }
                        Err(e) => {
                            eprintln!("when receiving oops {e}");
                        }
                    }
                }
            }
        }

I attempted to make my own struct in test that implements AsyncRead and AsyncWrite like this:

    
    #[derive(Debug, Clone)]
        struct MockStream {
            read_data: Vec<u8>,
            write_data: Vec<u8>,
        }
       impl AsyncRead for MockStream {
            fn poll_read(
                self: std::pin::Pin<&mut Self>,
                cx: &mut std::task::Context<'_>,
                buf: &mut tokio::io::ReadBuf<'_>,
            ) -> std::task::Poll<std::io::Result<()>> {
                let size: usize = min(self.read_data.len(), buf.remaining());
                buf.put_slice(&self.read_data[..size]);
                Poll::Ready(Ok(()))
            }
        }
        impl AsyncWrite for MockStream {
            fn poll_write(
                self: std::pin::Pin<&mut Self>,
                cx: &mut std::task::Context<'_>,
                buf: &[u8],
            ) -> std::task::Poll<Result<usize, std::io::Error>> {
                //copy from buf to our write
          
                let aaa = buf.len();
                unsafe {
                    let pa: *mut Vec<u8> = &mut self.get_unchecked_mut().write_data;
                    let mut aa = Vec::from(buf);
                    let pb: *mut Vec<u8> = &mut aa;
                    ptr::swap(pa, pb);
                }
    
                Poll::Ready(Ok(aaa))
            }
    
            fn poll_flush(
                self: std::pin::Pin<&mut Self>,
                cx: &mut std::task::Context<'_>,
            ) -> std::task::Poll<Result<(), std::io::Error>> {
                Poll::Ready(Ok(()))
            }
    
            fn poll_shutdown(
                self: std::pin::Pin<&mut Self>,
                cx: &mut std::task::Context<'_>,
            ) -> std::task::Poll<Result<(), std::io::Error>> {
                Poll::Ready(Ok(()))
            }
        }

In my test I want to do something like

&#x200B;

    // put some data on read_stream_cl1 which should be sent to write_s_2(i want to verify with assert)
    // put data on the other stream as well and check similar thing
    tokio::select! {
                _l = process_client(ch, read_stream_cl1, write_s_1, 1) => {
    
                }
                _k = process_client(ch1, read_stream_cl2, write_s_2, 2) => {
    
                }
            }
    

What are my options? Thank you so much!

---

### Post 142
**r/learnrust** · score=6 · comments=1 · upvote_ratio=1.00 · age=1356d · [permalink](https://reddit.com/r/learnrust/comments/xa1rmq/how_do_i_implement_asynchronous_jobs_for_bat/)

**How do I implement asynchronous jobs for `.bat` scripts in rust?**

Currently I have:

* A struct with types `(PathBuf, Status)` where `Status` is enum and has values `standby, running, exit`
* job with status as `standby` and location of batchfile as `PathBuf`
* Dispatch a task (in this case a `.bat` file) with `pathbuf` as the location of the file and setting status to `running`

I am using [tokio::Process::command](https://docs.rs/tokio/latest/tokio/process/struct.Command.html#)

What I wanna be able to do is:

* Call the function `execute` in an unblocking way such that it updates the value to `running` and I can read this value too i.e. I know what stage the job is at
* Set it to `exit` when I am done

Full code: [https://github.com/sn99/job-dispatcher/blob/master/src/job.rs](https://github.com/sn99/job-dispatcher/blob/master/src/job.rs)

The way I am currently calling it:

    use job_dispatcher::job::Job;
    
    #[tokio::main]
    async fn main() {
        let path = "C:\\Users\\sn99\\Downloads\\privacy-script.bat";
        let mut job_a = Job::new("trash", path);
    
        let path = "C:\\Users\\sn99\\Downloads\\file.bat";
        let mut job_b = Job::new("text", path);
    
        let path = "C:\\Users\\sn99\\Downloads\\time.bat";
        let mut job_c = Job::new("time", path);
    
        println!(
            "{:?} {:?} {:?}",
            job_a.get_status(),
            job_b.get_status(),
            job_c.get_status()
        );
    
        tokio::join!(job_a.execute(), job_b.execute(), job_c.execute());
    
        println!(
            "{:?} {:?} {:?}",
            job_a.get_status(),
            job_b.get_status(),
            job_c.get_status()
        );
    
        println!(
            "{:?} {:?} {:?}",
            job_a.get_status(),
            job_b.get_status(),
            job_c.get_status()
        );
    }
    

Which prints something like:

    Standby Standby Standby
    Exit(0) Exit(0) Exit(0)
    Exit(0) Exit(0) Exit(0)

Whereas I would like to to print something like:

    Standby Standby Standby
    Running Running Exit(0)
    Exit(0) Exit(0) Exit(0)

---

### Post 143
**r/rust** · score=5 · comments=4 · upvote_ratio=0.69 · age=387d · [permalink](https://reddit.com/r/rust/comments/1kfevgy/seeking_review_rusttokio_channel_with/)

**Seeking Review: Rust/Tokio Channel with Counter-Based Watch for Reliable Polling**

Hi Rustaceans! 

I’ve been working on a Rust/Tokio-based channel implementation to handle UI and data processing with reliable backpressure and event-driven polling, and I’d love your feedback. My goal is to replace a dual bounded/unbounded mpsc channel setup with a single bounded mpsc channel, augmented by a watch channel to signal when the main channel is full, triggering polling without arbitrary intervals. After exploring several approaches (including mpsc watcher and watch with mark\_unchanged), I settled on a counter-based watch channel to track try\_send failures, ensuring no signals are missed, even in high-load scenarios with rapid try\_send calls. 



Below is the implementation, and I’m seeking your review on its correctness, performance, and usability. Specifically, I’d like feedback on the recv method’s loop-with-select! design, the counter-based watch approach, and any potential edge cases I might have missed.

Context

* Use Case: UI and data processing where the main channel handles messages, and a watcher signals when the channel is full, prompting the consumer to drain the channel and retry sends.
* Goals:
   * Use a single channel type (preferably bounded mpsc) to avoid unbounded channel risks.
   * Eliminate arbitrary polling intervals (e.g., no periodic checks).
   * Ensure reliable backpressure and signal detection for responsiveness.

&#8203;

    use tokio::sync::{mpsc, watch};
    
    /// Error type for PushPollReceiver when the main channel is empty or closed.
    #[derive(Debug, PartialEq)]
    pub enum PushMessage<T> {
      /// Watcher channel triggered, user should poll.
      Poll,
      /// Received a message from the main channel.
      Received(T),
    }
    
    /// Error returned by `try_recv`.
    #[derive(PartialEq, Eq, Clone, Copy, Debug)]
    pub enum TryRecvError {
      /// This **channel** is currently empty, but the **Sender**(s) have not yet
      /// disconnected, so data may yet become available.
      Empty,
      /// The **channel**'s sending half has become disconnected, and there will
      /// never be any more data received on it.
      Disconnected,
    }
    
    #[derive(PartialEq, Eq, Clone, Copy)]
    pub struct Closed<T>(pub T);
    
    /// Manages sending messages to a main channel, notifying a watcher channel when full.
    #[derive(Clone)]
    pub struct PushPollSender<T> {
      main_tx: mpsc::Sender<T>,
      watcher_tx: watch::Sender<usize>,
    }
    
    /// Creates a new PushPollSender and returns it along with the corresponding receiver.
    pub fn push_poll_channel<T: Send + Clone + 'static>(
      main_capacity: usize,
    ) -> (PushPollSender<T>, PushPollReceiver<T>) {
      let (main_tx, main_rx) = mpsc::channel::<T>(main_capacity);
      let (watcher_tx, watcher_rx) = watch::channel::<usize>(0);
      let sender = PushPollSender {
        main_tx,
        watcher_tx,
      };
      let receiver = PushPollReceiver {
        main_rx,
        watcher_rx,
        last_poll_count: 0,
      };
      (sender, receiver)
    }
    
    impl<T: Send + Clone + 'static> PushPollSender<T> {
      /// Sends a message to the main channel, or notifies the watcher if the main channel is full.
      pub async fn send(&self, message: T) -> Result<(), mpsc::error::SendError<T>> {
        self.main_tx.send(message).await
      }
    
      pub fn try_send(&self, message: T) -> Result<(), Closed<T>> {
        match self.main_tx.try_send(message) {
          Ok(_) => Ok(()),
          Err(err) => {
            match err {
              mpsc::error::TrySendError::Full(message) => {
                // Check if watcher channel has receivers
                if self.watcher_tx.is_closed() {
                  return Err(Closed(message));
                }
    
                // Main channel is full, send to watcher channel
                self
                  .watcher_tx
                  .send_modify(|count| *count = count.wrapping_add(1));
                Ok(())
              }
              mpsc::error::TrySendError::Closed(msg) => Err(Closed(msg)),
            }
          }
        }
      }
    }
    
    /// Manages receiving messages from a main channel, checking watcher for polling triggers.
    pub struct PushPollReceiver<T> {
      main_rx: mpsc::Receiver<T>,
      watcher_rx: watch::Receiver<usize>,
      last_poll_count: usize,
    }
    
    impl<T: Send + 'static> PushPollReceiver<T> {
      /// After receiving `PushMessage::Poll`, drain the main channel and retry sending
      /// messages. Multiple `Poll` signals may indicate repeated `try_send` failures,
      /// so retry sends until the main channel has capacity.
      pub fn try_recv(&mut self) -> Result<PushMessage<T>, TryRecvError> {
        // Try to receive from the main channel
        match self.main_rx.try_recv() {
          Ok(message) => Ok(PushMessage::Received(message)),
          Err(mpsc::error::TryRecvError::Empty) => {
            let current_count = *self.watcher_rx.borrow();
            if current_count.wrapping_sub(self.last_poll_count) > 0 {
              self.last_poll_count = current_count;
              Ok(PushMessage::Poll)
            } else {
              Err(TryRecvError::Empty)
            }
          }
          Err(mpsc::error::TryRecvError::Disconnected) => Err(TryRecvError::Disconnected),
        }
      }
    
      /// Asynchronously receives a message or checks the watcher channel.
      /// Returns Ok(Some(T)) for a message, Ok(None) for empty, or Err(PollOrClosed) for poll trigger or closure.
      pub async fn recv(&mut self) -> Option<PushMessage<T>> {
        loop {
          tokio::select! {
              msg = self.main_rx.recv() => return msg.map(PushMessage::Received),
              _ = self.watcher_rx.changed() => {
                  let current_count = *self.watcher_rx.borrow();
                  if current_count.wrapping_sub(self.last_poll_count) > 0 {
                      self.last_poll_count = current_count;
                      return Some(PushMessage::Poll)
                  }
              }
          }
        }
      }
    }



---

### Post 144
**r/learnrust** · score=5 · comments=3 · upvote_ratio=0.86 · age=856d · [permalink](https://reddit.com/r/learnrust/comments/19d9xad/configuration_to_be_usedshared_in_a_hypertokio/)

**configuration to be used/shared in a Hyper/Tokio async server**

Hello all,   


I'm looking for guidance here.  

So let's start with what I have:  

I wrote a reverse proxy server that uses Hyper and Tokio, and that works fine. There is a loop that calls a Hyper service with `service_fn` and I'm using `hyper::Request::Incoming` there . 
That all works great. 


I would like to now define a configuration file, at the moment I chose JSON file that does Host header matching for the domain and then would, ideally, also be able to match via the URI. 

JSON file looks like this:

```json 
{
  "server": {
    "ipaddress": "0.0.0.0",
    "port": 8080,
    "ssl_cert": "ssl/domain.crt",
    "ssl_key": "ssl/domain.key"
  },
  "route": {
    "domain.com": [
      {
        "uri": "/",
        "cluster": "default"
      }
    ]
  },
  "cluster": {
    "default": {
      "endpoint": "127.0.0.1",
      "port": 8086
    }
  }
}
```


Once the conditions are fulfilled, then match to which of the backend servers I'd send the request to. 


I can't find a nice clean way to get this configuration file to be passed to the Hyper service to do the logic. 

I was able to get it by moving off `serde_json` parsing into `Struct` by it parsing as untyped. Dealing with that looks clumsy. 

So this data is read only and no modifications from any threads would be needed.

Second Idea would be to process the JSON file and create in-memory cache (looked at Moka https://github.com/moka-rs/moka ) with parsed JSON to have KV structure... Basically "Host+URI" as key then it returns the `cluster` value. 
In my mind, in theory, it should work fine. 


But I'm probably barking at the wrong tree, and there might be better approach to what I want to achieve. 

Reason why I'm doing this is to write a reverse proxy that I can use to match and examine traffic, as a side/hobby project, and learn more Rust in the process.


Thank you in advance!

Edit:

Found this wonderful example that has solved another problem that I was having, and dealing with returning a custom `hyper::Response` if criteria is not mached:

https://users.rust-lang.org/t/return-different-body-type-in-hyper-response/86600


And I can deal with this in the main loop, with the logic, without passing anything to the separate method. 
So far I'm trialing `moka` to see if it will work for the above use case.

---

### Post 145
**r/learnrust** · score=5 · comments=10 · upvote_ratio=0.78 · age=231d · [permalink](https://reddit.com/r/learnrust/comments/1o1o8ml/how_can_i_improve_this_code_minimal_axum_app_with/)

**How can I improve this code (minimal Axum app with shared state containing Tera)?**

How can I improve the code below to make it more idiomatic Rust or enhance its quality? I am getting back to learning Rust and could use your help, please.

    use axum::extract::State;
    use axum::{Router, response::Html, routing::get};
    use std::net::SocketAddr;
    use std::sync::Arc;
    use tera::{Context, Result, Tera};
    
    struct AppState {
        tera: Tera,
    }
    
    impl AppState {
        pub fn new() -> Result<Arc<AppState>> {
            Ok(Arc::new(AppState { tera: init_tera()? }))
        }
    }
    
    #[tokio::main]
    async fn main() {
        //let mut tera = Tera::new("templates/**/*").unwrap();
        //tera.autoescape_on(vec!["html"]); // Or configure as needed
    
        let app = Router::new()
            .route("/", get(render_template))
            .with_state(AppState::new().unwrap());
    
        let addr = SocketAddr::from(([127, 0, 0, 1], 3000));
        println!("Listening on http://{}", addr);
        axum::serve(tokio::net::TcpListener::bind(&addr).await.unwrap(), app)
            .await
            .unwrap();
    }
    
    fn init_tera() -> Result<Tera> {
        let mut tera = Tera::new("templates/**/*")?;
        //tera.autoescape_on(vec!["html"]); // Or configure as needed
        Ok(tera)
    }
    
    async fn render_template(State(state): State<Arc<AppState>>) -> Html<String> {
        let mut context = Context::new();
        context.insert("name", "Bob");
    
        let rendered_html = state.tera.render("index.html", &context).unwrap();
        Html(rendered_html)
    }

---

### Post 146
**r/learnrust** · score=5 · comments=2 · upvote_ratio=1.00 · age=503d · [permalink](https://reddit.com/r/learnrust/comments/1hxm51r/tokio_vs_rayon_for_blocking_tasks/)

**tokio vs rayon for blocking tasks**

After reading [this](https://www.reddit.com/r/rust/comments/1hxbg3k/does_your_project_really_need_async/) post\*, it got me thinking about a current project of mine. When I wrote the code I was new to async (though, [this](https://ibraheem.ca/posts/too-many-web-servers/) blog post helped me a lot in understanding the motivation behind it), so I wrote most of the code in async, because I used async for TCP connections (I thought, once using async, (almost) everything has to be async to be able to interface with the necessarily async code). Now that I gained a lot more experience, I realise most of the code uses async due to usage of tokio channels, which I thought had to be awaited.

I am thinking about rewriting it using sync code by mostly replacing awaiting with blocking calls, but I would keep the TCP handling code async (it is fairly low traffic). The motivation is mainly simplicity rather than performance.

I wonder whether it is alright to use the blocking tokio tasks for all the (to-be) synchronous code, or whether it would be better to use a threadpool from a crate like rayon (which I am already using for parallel iterators for light image processing).

Additional note: I am using egui for user interface, so a lot of the code is synchronous anyway (or has to interact with synchronous code - spawn task on user interaction, do something, submit result mainly as shared state in mutex - all synchronously).

The end result would be a small part of async code dealing with TCP connections, the rest would be synchronous using either threadpool from rayon or blocking tasks from tokio. Is this feasible? Without much change in performance (+-10%)? Will the code be simpler? I am not 100% decided whether I will actually implement this. I will see based on the comments and further research.

So far, I have not noticed any sort of bottlenecks or synchronization issues, but I am 100% sure I am blocking the async runtime by doing mostly synchronous work.

Any thoughts/remarks/insight will be greatly appreciated.

\* I have read many of the comments in the post and agree that the post is somewhat questionable in its statement. Like many of the comments said, there are particular cases where async is the best way to go and other cases, where ordinary threads/threadpool may be sufficient. It just got me thinking about my own usage of async and what the alternatives would involve.

---

### Post 147
**r/learnrust** · score=5 · comments=13 · upvote_ratio=0.86 · age=982d · [permalink](https://reddit.com/r/learnrust/comments/16mbue2/how_can_i_derive_serdeserialize_for_types_defined/)

**How can I derive serde::Serialize for types defined outside of the crate?**

Hi,

I'm obviously a beginner rustafarian. I'm trying to do a simple web application but stumbled upon a case I can't wrap my head around. I'm working with axum, tokio, serde, tera for backend templating, and sqlx (with postgres).

Essentially, I'm trying to \`sqlx::query\_as!(Company, "select \* from companies").fetch\_one(&pool)\`.  
But because I'm using UUIDs (and I have sqlx feature uuid enabled) I've created a struct named \`Company\` with an id field of type sqlx::types::Uuid. The problem is that I can't serialize the id field in my Company struct, and I can't derive or implement Serialize trait myself (compiler complains about implementing traits from external packages for external types). So I don't know how to move forward here.

Below is just a minimal example (as small as I could) to describe my problem

```rust
#[tokio::main]
async fn main() {
    let pool = sqlx::postgres::PgPoolOptions::new()
        .max_connections(5)
        .connect("postgres:///my_db")
        .await
        .unwrap();

    let router = axum::Router::new()
        .route("/", axum::routing::get(root))
        .with_state(pool);

    axum::Server::bind(&"0.0.0.0:3000".parse().unwrap())
        .serve(router.into_make_service())
        .await
        .unwrap();
}

// Here lies my issue
// the trait bound `Uuid: Serialize` is not satisfied
#[derive(Debug, serde::Serialize)]
struct Company {
    id: sqlx::types::Uuid,
    name: String,
    slug: String,
}

// Just a small example of how I sort of use query_as.
// Except, I have a larger struct for state (not just the pool like here)
async fn root(
    axum::extract::State(pool): axum::extract::State<sqlx::postgres::PgPool>,
) -> &'static str {
    let companies = sqlx::query_as!(Company, "select * from companies")
        .fetch_one(&pool)
        .await
        .unwrap();

    "Hello World!"
}
```

How can I implement Serialize for a type that was defined outside of my current working crate?

The message I get is:

```
the trait bound `Uuid: Serialize` is not satisfied
the following other types implement trait `Serialize`:
  bool
  char
  isize
  i8
  i16
  i32
  i64
  i128
and 141 others
```

---

### Post 148
**r/learnrust** · score=5 · comments=1 · upvote_ratio=1.00 · age=852d · [permalink](https://reddit.com/r/learnrust/comments/1abmlkf/connecting_to_a_remote_db_using_public_key_file/)

**Connecting to a remote db using public key file in Rust**

Hello everyone. So I have just started experimenting with database crate like rust-postgres. Normally I have this javascript code to connect to remote postgres database when it's mapped to local port on my pc using `ssh -L` command and it works fine with this javascript code below.

    import postgres from 'postgres'
    
    const sql = postgres({
      user: 'art',
      password: 'some-password',
      host: 'localhost',
      port: 22944,
      dbname: 'ziber'
    })

I tried to connect `tokio-postgres` to the database too using the same method and this code below.

    #[tokio::main]
    async fn main() -> Result<(), tokio_postgres::Error> {
        let (client, connection) = tokio_postgres::connect(
            "user=art password='some-password' host=localhost port=22944 dbname=ziber",
            tls,
        )
        .await
        .unwrap();
    
        tokio::spawn(async move {
            if let Err(e) = connection.await {
                eprintln!("connection error: {}", e);
            }
        });
    
        println!("connected");
        Ok(())
    }

This code errors out saying `no pg_hba.conf entry for host \"...\", user \"art\", database \"ziber\", no encryption`  So it looks like I needed to enable tls connection. So I tried to use `postgres-native-tls` and `postgres-openssl` but both of them failed to parse my public key file (my public key file is in `ssh` public key format). So I am at lost right now about how could I connect my program locally to the cloud database. Thank you so much for any help.

---

### Post 149
**r/learnrust** · score=5 · comments=16 · upvote_ratio=0.86 · age=1580d · [permalink](https://reddit.com/r/learnrust/comments/sewrgn/how_do_you_return_a_future_and_let_the_client/)

**How do you return a future, and let the client code call .await on it later?**

EDIT
Thanks a lot, I think the answers cleared it up. I was missing the part about how an async fn() wraps the entire body of the function into an async block, so nothing in it actually gets executed until the calling code awaits on the returned block.

I started to get better at understanding futures in rust, but now I've hit a problem that I can't
figure out. Given the code below:

    use std::process::Output;
    use std::time::Duration;
    use tokio::process::Command;
    use tokio::time::sleep;
    
    
    #[tokio::main(flavor = "current_thread")]
    async fn main() -> Result<(), std::io::Error> {
        let output = Command::new("echo")
        .args(["hi"])
        .output()
        .await?;
        dbg!(output);
        Ok(())
    }

Everything works great. However, if I try to write my own function that returns a future, I run
into problems. Let's say I have an async fn that does some processing, and then returns a future that will eventually resolve with the output of a command. Note that I **do not want to return the output of the command**, I specifically want to return the future itself, so that the client code can decide when to start polling it.
My first attempt was this:


    async fn mycommand() -> Result<Output, std::io::Error> {
        sleep(Duration::from_secs(1)).await; // do some processing, figure out what command to run
        Command::new("echo")
        .args(["hi"])
        .output() // Return the future, let the client can call .await on it later
    }

This gives me an error about:

       --> src/main.rs:22:5
        |
    22  | /     Command::new("echo")
    23  | |     .args(["hi"])
    24  | |     .output()
        | |_____________^ expected enum `Result`, found opaque type
        |
       ::: /home//.cargo/registry/src/github.com-1ecc6299db9ec823/tokio-1.16.1/src/process/mod.rs:820:33
        |
    820 |       pub fn output(&mut self) -> impl Future<Output = io::Result<Output>> {
        |                                   ---------------------------------------- the found opaque type
        |
        = note:     expected enum `Result<Output, std::io::Error>`
                found opaque type `impl Future<Output = Result<Output, std::io::Error>>`
    help: consider `await`ing on the `Future`
        |
    24  |     .output().await
        |              ++++++

This seems strange for two reasons. First, my assumption was that if I have an async fn, then
the compiler will automatically desugar the return type into impl Future<...>, without me
explicitly writing it out. Second, I don't want to call await on the future, because then that
would start polling it, and hold up the thread. I want to return the future to the client code,
so that eg. if it has to call this function multiple times, it can gather all the futures, and
start polling them in parellel with join!().

If I change the return type to:

    async fn mycommand() -> impl Future<Output=Result<Output, std::io::Error>> {

Then the code compiles, however, now the client code has to call await twice, to actually get to
the output, since I assume I have a future wrapped inside a future:

    mycommand().await.await;

What would be the correct way to return a future, and letting the client code call await on it?

---

### Post 150
**r/learnrust** · score=5 · comments=5 · upvote_ratio=0.86 · age=1120d · [permalink](https://reddit.com/r/learnrust/comments/136fugn/tcpsocket_read_error_with_wrk/)

**TcpSocket read error (with wrk)**

Im creating multithreaded async http server for learning purposes and i'm facing problem when benchmarking with [wrk](https://github.com/wg/wrk). I get socket read errors on every connection:  

    x@y> wrk --connections 100 --duration 1s --threads 1 http://127.0.0.1:8000 
    Running 1s test @ http://127.0.0.1:8000
    1 threads and 100 connections
    Thread Stats   Avg      Stdev     Max   +/- Stdev
    Latency     4.05ms    1.47ms   9.25ms   65.79%
    Req/Sec    11.21k   381.55    11.76k    70.00%
    11204 requests in 1.01s, 307.02KB read
    Socket errors: connect 0, read 11204, write 0, timeout 0
    Requests/sec:  11124.70
    Transfer/sec:    304.84KB  

If i send request with curl, Insomnia, or with simple app i created with rust + tokio tcpstream to send thousands of requests concurrently to my server, i get no errors at all. My code looks something like this:  

EDIT: replicated with very simple example  

    fn main() {
        let listener = TcpListener::bind("127.0.0.1:8000").unwrap();

        for conn in listener.incoming() {
            let stream = conn.unwrap();
            handle_conn(stream);
        }
    }  

    fn handle_conn(mut stream: std::net::TcpStream) {
        let mut buf = vec![0; 1024];
        stream.read(&mut buf).unwrap();
        let res = HttpResponse::ok();
        stream.write_all(&res.to_vec()).unwrap();
        stream.flush().unwrap();
    }

HttpResponse:   

    HTTP/1.1 200 OK\r\n
    Content-Length: 2\r\n
    Content-Type: text/plain\r\n
    \r\n
    OK

There is no errors anywhere else than with wrk, also tested with rewrk (wrk alternate written in rust) and got same socket errors. Any ideas what those socket read errors mean and why those only occurs with wrk/rewrk, and how to get rid of them?

---

### Post 151
**r/learnrust** · score=5 · comments=1 · upvote_ratio=1.00 · age=1016d · [permalink](https://reddit.com/r/learnrust/comments/15rvfv4/how_to_create_basic_async_code/)

**How to create basic async code**

I have a 3rd party native library for communication with a camera and I would like to integrate it with with tokio. I have gone through the [async book](https://rust-lang.github.io/async-book/) as well as the [tokio tutorial](https://tokio.rs/tokio/tutorial) but I am none the wiser in creating async code. I only need to async this task: start exposure, read exposure status repeatedly until it finishes, read the image data, return the data.

How would I go about implementing it?

---

### Post 152
**r/learnrust** · score=5 · comments=2 · upvote_ratio=1.00 · age=1114d · [permalink](https://reddit.com/r/learnrust/comments/13cy9fb/how_to_make_the_code_concurrent/)

**How to make the code concurrent?**

How to make the code concurrent?

Hi! I'm working on a Proof of Concept of shared library on Rust which contains business logic for mobile. My current PoC is working ok except of concurrency.

Basic architecture:

• Mobile application sends `JobRequest` object to `Engine` (`Engine` is a Rust static lib).

• `Engine` wraps the call into `tokio::spawn` so `Engine` is non blocking. It's what I want.

• When the `JobRequest` is done `Engine` sends back a response with a callback. Also working fine.

There is another concept that I called a `Widget`. It has nothing common with another Widgets in another languages and frameworks. My `Widget` is (logic + state) container for a single UI element. Imagine a feed of posts on Reddit. Each post is a separate `Widget` which knows how to handle likes/dislikes/etc., it knows how to download images/etc. So it contains all logic and also the state (title, text, number of likes, etc.). Actions can mutate state generally.

In `Engine` I have a `WidgetManager` which holds all `Widgets`. (There are synchronous `add_widget` and `remove_widget` which I call on UI element init and dealloc/free/deinit appropriate, respectively. They are working as expected, just omitted).
```
pub struct WidgetsManager {
    post_widgets: HashMap<u64, PostWidget>,
    // ... another widgets
}
```

`WidgetManager` is a singleton and I hold it in a static
```
lazy_static! {
    static ref WIDGET_MANAGER: std::sync::Arc<tokio::sync::RwLock<WidgetsManager>>  = std::sync::Arc::new(tokio::sync::RwLock::new(WidgetsManager::new()));
}
```


The issue in the next code

```
pub async fn process_job(job: JobRequest) -> JobResponse {
    let mut widget = WIDGET_MANAGER.write().await;
    widget_manager.process(job).await
}

async fn process(&mut self, job: JobRequest) -> JobResponse {
    match &job.code {
        JobCode::PostWidgetDoWork => self.process_post_widget_job(job).await,
    }
}

async fn process_post_widget_job(&mut self, job: JobRequest) -> JobResponse {
    let widget_id = job.widget_id;
    let widget = self.post_widgets.get_mut(&widget_id);
    match widget {
        Some(widget) => widget.process_job(job).await,
        None => JobResponse::widget_not_found_error(job.id, job.widget_id),
    }
}
```

On a line `let widget = self.post_widgets.get_mut(&widget_id);` I need to get a mutable `Widget` because it can mutate it's state so I need to call `let mut widget = WIDGET_MANAGER.write().await;` and not `read`.

Of course calling `write` leads to blocking concurrent executing of another jobs.

How can I change the code or architecture to make it works not only async but also concurrent?

Of course I'm newbie in Rust :)

---

### Post 153
**r/learnrust** · score=5 · comments=5 · upvote_ratio=1.00 · age=1454d · [permalink](https://reddit.com/r/learnrust/comments/v48vvm/axum_launch_system_command_then_kill_process/)

**Axum launch system command then kill process**

Hi,

I need to create an intern api who will launch some commands when I go on `/rec` then kill the process when I go on `/stop`.

For now I have this code in `main.rs`:

    use axum::{
        http::StatusCode,
        routing::{get, MethodRouter},
        Router,
    };
    use std::net::SocketAddr;
    use std::process::Command;
    use tower_http::trace::TraceLayer;
    use tracing::info;
    use tracing_subscriber::{layer::SubscriberExt, util::SubscriberInitExt};
    
    #[tokio::main]
    async fn main() {
        tracing_subscriber::registry()
            .with(tracing_subscriber::EnvFilter::new(
                std::env::var("RUST_LOG").unwrap_or_else(|_| "goreplay=debug,tower_http=debug".into()),
            ))
            .with(tracing_subscriber::fmt::layer())
            .init();
    
        let app = Router::new()
            .merge(get_rec())
            .merge(get_stop())
            .layer(TraceLayer::new_for_http());
    
        let addr = SocketAddr::from(([127, 0, 0, 1], 7878));
        info!("listening on {}", addr);
        axum::Server::bind(&addr)
            .serve(app.into_make_service())
            .await
            .unwrap();
    }
    
    fn get_rec() -> Router {
        async fn handler() -> &'static str {
            Command::new("top")
                .spawn()
                .expect("failed to execute process");
    
            "now recording"
        }
    
        route("/rec", get(handler))
    }
    
    fn get_stop() -> Router {
        async fn handler() -> &'static str {
            "recording is stopped"
        }
    
        route("/stop", get(handler))
    }
    
    fn route(path: &str, method_router: MethodRouter) -> Router {
        Router::new().route(path, method_router)
    }

Here my `cargo.toml`:

    [package]
    name = "goreplay"
    version = "0.1.0"
    edition = "2021"
    
    [dependencies]
    axum = "0.5.6"
    tokio = { version = "1.0", features = ["full"] }
    tracing = "0.1"
    tracing-subscriber = { version = "0.3", features = ["env-filter"] }
    tower-http = { version = "0.3.0", features = ["trace"] }

I put `top` command here so you can test my code but in production it will be something else ([gor](https://github.com/buger/goreplay) is your are interested). Just think of a process that doesn't end on its own (`top`,`tail`, etc.).

Do you know how I can kill the process launch in `/rec` with `/stop` ? I think there is better solution than using `kill -9` but unfortunetly I can't write it. Maybe with a singleton ?

---

### Post 154
**r/learnrust** · score=5 · comments=6 · upvote_ratio=1.00 · age=1629d · [permalink](https://reddit.com/r/learnrust/comments/rdicuj/two_rwlockread_are_blocking_each_other/)

**Two RwLock.read are blocking each other!**

In my project I have a main thread, and a sub thread. The sub thread needs to create another thread. All threads need to share some data.

This is somewhat my code:
```rust
use std::sync::{Arc, RwLock};

use rocket::tokio;

type Shared = Arc<RwLock<bool>>;

async fn do_smth1(r: Shared) {
    let _ = tokio::spawn(do_smth2(r.clone()));

    while *r.read().unwrap() {
        println!("1!");
    }
}

async fn do_smth2(r: Shared) {
    while *r.read().unwrap() {
        println!("2!");
    }
}

#[tokio::main]
async fn main () {
    let s = Shared::new(RwLock::new(true));

    let _ = tokio::spawn(do_smth1(s.clone()));
    
    while *s.read().unwrap() {
        println!("main!");
    }
}
```

I expected to get "1!", "2!" and "main!" in the console, but "2!" is never printed! Why is that like that and how can I fix this?

EDIT: Thanks to u/Diggsey I managed to solve my problem by using `rocket::tokio::RwLock` instead of `std::sync::RwLock`

---

### Post 155
**r/rust_gamedev** · score=5 · comments=11 · upvote_ratio=1.00 · age=4085d · [permalink](https://reddit.com/r/rust_gamedev/comments/2zv84q/async_patterns_in_rust_games/)

**Async patterns in Rust games**

Hey all,

I've been hard at work trying to get my rust [roguelike tutorial](http://jaredonline.svbtle.com/roguelike-tutorial-table-of-contents) to compile with Rust 1.0.0-nightly and am running into a lot of issues with the borrow checker (that apparently weren't caught before).

A lot of it has to do with needing mutable access to the [rendering component](https://github.com/jaredonline/rust-roguelike/blob/master/src/rendering/renderers.rs#L27) (which [needs to be mutable](https://github.com/jaredonline/rust-roguelike/blob/master/src/rendering/renderers.rs#L68) in order to [render things](https://github.com/tomassedovic/tcod-rs/blob/master/src/lib.rs#L248)) in [more than one place](https://github.com/jaredonline/rust-roguelike/blob/master/src/map.rs#L40-L43).

I realized that if I could safely design a way for multiple things to have mutable references to it (via Arc, Rc, Mutex and friends) then I could probably do my work in parallel.

I wrote up [this quick prototype](https://gist.github.com/jaredonline/84237bb323f0d1ed2b60), but wanted some feedback on whether or not this is a good pattern before I dive in and implement it for my game. Thanks in advance!

---

### Post 156
**r/rust** · score=4 · comments=9 · upvote_ratio=0.66 · age=177d · [permalink](https://reddit.com/r/rust/comments/1pbgia4/benchmarks_rust_cdc_framework_deep_dive_on_async/)

**Benchmarks] Rust CDC framework: Deep dive on async performance, ZSTD vs GZIP, and concurrency patterns**

Just published comprehensive benchmarks for Rigatoni, a CDC framework I've been building in Rust. Some interesting findings on async I/O patterns, compression trade-offs, and concurrent S3 writes.

**Context**:

Rigatoni streams MongoDB change events to S3 with configurable batching, serialization (JSON/Parquet/Avro), and compression. Built on Tokio with heavy use of async/await and channels.

**Benchmark Categories:**

  1. Core event processing (no I/O)

  2. Serialization formats and compression

  3. Concurrent S3 writes scaling

  4. Memory patterns and state management

  5. Advanced processing (filtering, deduplication, grouping)

**Key Insights:**

  1. Compression Performance (1000 events to S3):

  \- JSON + ZSTD: 7.58ms (baseline, fastest)

  \- JSON + GZIP: 8.77ms (+16%)

  \- JSON uncompressed: 11.79ms (+56%)

  \- Parquet: 12.36ms (+63%)

ZSTD wins decisively at scale. Overhead negligible for small batches, but significant benefit at 100+ events.

  2. Concurrency Scaling (1000 events each):

  \- 2 concurrent: 5.06ms (99% efficiency - near linear!)

  \- 4 concurrent: 8.36ms (61% efficiency)

  \- 8 concurrent: 15.16ms (33% efficiency)

  Tokio task overhead manageable up to 4x, then diminishes. Likely contention on S3 client internals or LocalStack.

  3. Filtering Cost:

  \~2ns per event for operation type filtering. Essentially branch prediction + enum comparison overhead. Use liberally.

  4. Memory/State Store:

  In-memory state operations: \~450ns/op, consistent across 10-1000 ops. Arc cloning: \~750ns/event. Excellent cache locality.

**Methodology:**

  \- [Criterion.rs](http://Criterion.rs) with 10-100 samples per benchmark

  \- LocalStack (eliminates AWS network latency variance)

  \- GitHub Actions for CI/CD regression tracking

  \- Statistical analysis: mean, median, stddev, outlier detection

**Production Configs from Benchmarks:**

  // Balanced config (most workloads)

  .batch\_size(500)           // <10% overhead vs smaller batches

  .batch\_timeout\_ms(50)      // Tight latency

  .max\_concurrent\_writes(3)  // Before efficiency cliff

**Open Questions:**

  1. Parquet performance: Is 63% slowdown inherent to columnar encoding or can we optimize?

  2. Concurrency plateau: Is this LocalStack-specific or real S3 pattern?

  3. Memory patterns show 2.6ms for 1K events (3.3x basic batch) - allocation overhead worth profiling?

**Full report with graphs, tables, and config recommendations:**

  📊 [https://valeriouberti.github.io/rigatoni/performance](https://valeriouberti.github.io/rigatoni/performance)

  Repo: [https://github.com/valeriouberti/rigatoni](https://github.com/valeriouberti/rigatoni)

Interested in feedback on benchmark methodology, async patterns, or CDC architecture in Rust!

---

### Post 157
**r/rust** · score=4 · comments=0 · upvote_ratio=0.64 · age=99d · [permalink](https://reddit.com/r/rust/comments/1r71bql/the_evolution_of_async_rust_from_tokio_to/)

**The Evolution of Async Rust: From Tokio to High-Level Applications**

(no body — link/image post)

---

### Post 158
**r/learnrust** · score=4 · comments=14 · upvote_ratio=0.75 · age=657d · [permalink](https://reddit.com/r/learnrust/comments/1encqvb/how_does_offloading_to_a_thread_pool_improves/)

**How Does Offloading to a Thread Pool Improves Performance?**

I was reading Luca Palmieri's book, *Zero to Production in Rust* (btw, it's a great book). In the chapter "Securing Our API" under the section "Do Not Block the Async Executor," the author benchmarks the `argon2` password verification function, which takes roughly 10ms. He explains that under load, this can cause the infamous **blocking** problem. His solution is to offload it to a separate thread pool using `tokio::task::spawn_blocking`.

What I don't understand is how this actually helps. Let's say a user is trying to log in. The flow would look like this:

    |
    |
    |

With the thread pool, it becomes:

    |
       |
    |

So, the user still has to wait the same amount of time for verification. The main thread still needs the result of the Argon2 verification to continue and return a response to the user, so I don’t see where the benefit is.

Here is the relevant code: [zero-to-production/src/authentication/password.rs](https://github.com/LukeMathWalker/zero-to-production/blob/main/src/authentication/password.rs#L61).

---

### Post 159
**r/learnrust** · score=4 · comments=2 · upvote_ratio=1.00 · age=430d · [permalink](https://reddit.com/r/learnrust/comments/1jifesl/why_does_tokiotaskjoinset_require_spawned_futures/)

**Why does tokio::task::JoinSet require spawned futures to be static? Shouldn't it be sufficient for the Future to outlive the JoinSet?**

Never mind, I figured it out. JoinSet allows tasks to be detached. For that to work the Futures must be static. Leaving the rest of this in case anyone else has the same question.

Original post:

>When the JoinSet is dropped, all tasks in the JoinSet are immediately aborted.

[https://docs.rs/tokio/latest/tokio/task/struct.JoinSet.html](https://docs.rs/tokio/latest/tokio/task/struct.JoinSet.html)

I think select!() doesn't have this limitation (this compiles):

    async fn do_stuff_async(_my_string: &String) {
        // async work
    }
    
    async fn more_async_work(_my_string: &String) {
        // more here
    }
    
    #[tokio::main]
    async fn main() {
        let my_string = "My String".to_string();
        tokio::select! {
            _ = do_stuff_async(&my_string) => {
                println!("do_stuff_async() completed first")
            }
            _ = more_async_work(&my_string) => {
                println!("more_async_work() completed first")
            }
        };
    }

[https://play.rust-lang.org/?version=stable&mode=debug&edition=2024&gist=0ee17e6e446e47e0ba294e5de9607c56](https://play.rust-lang.org/?version=stable&mode=debug&edition=2024&gist=0ee17e6e446e47e0ba294e5de9607c56)

This does not compile:

    use tokio::task::JoinSet;
    
    async fn do_stuff_async(_my_string: &String) {
        // async work
    }
    
    async fn more_async_work(_my_string: &String) {
        // more here
    }
    
    #[tokio::main]
    async fn main() {
        let my_string = "My String".to_string();
        
        let mut set = JoinSet::new();
    
        set.spawn(do_stuff_async(&my_string));
        set.spawn(more_async_work(&my_string));
        set.join_all();
    }

[https://play.rust-lang.org/?version=stable&mode=debug&edition=2024&gist=7fc7341a4101d2d1d393deca6a60662b](https://play.rust-lang.org/?version=stable&mode=debug&edition=2024&gist=7fc7341a4101d2d1d393deca6a60662b)

Is there something I'm missing?

---

### Post 160
**r/learnrust** · score=4 · comments=5 · upvote_ratio=1.00 · age=979d · [permalink](https://reddit.com/r/learnrust/comments/16oidow/need_help_test_times_out_and_i_dont_understand/)

**Need help: test times out and I don't understand why (code from zero2prod)**

Hello,

At the beginning of the Rust book [zero2prod](https://www.zero2prod.com), the author writes a simple integration test for a health check route in a simple app that uses actix-web, that just returns 200 OK. I use the same code, that compiles fine, with no Clippy warning, but the test times out with the message "test health\_check has been running for over 60 seconds" without running the assertions at all. I tried running with \`cargo watch -x clippy -x test -x run \`, \`cargo test\`, \`cargo test --release\`, same result.  The route works just fine with \`cargo run\`. I have no idea what's happening, any help appreciated.  


Below the various files (the code is part of the free book sample so I'm not "leaking" paid content).

    ~ cargo watch -x clippy -x test -x run                                                                                                              0 [17:06:20]
    [Running 'cargo clippy && cargo test && cargo run']
        Finished dev [unoptimized + debuginfo] target(s) in 0.09s
        Finished test [unoptimized + debuginfo] target(s) in 0.11s
         Running unittests src/lib.rs (target/debug/deps/zero2prod-5e6dac393991c08a)
    
    running 0 tests
    
    test result: ok. 0 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s
    
         Running unittests src/main.rs (target/debug/deps/zero2prod-408e157a7b65e501)
    
    running 0 tests
    
    test result: ok. 0 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s
    
         Running tests/health_check.rs (target/debug/deps/health_check-88d0cde6088449b8)
    
    running 1 test
    test health_check_works has been running for over 60 seconds
    # ...hanging here for ever until I changed some code...

  


    //! tests/health_check.rs
    
    // `tokio::test` is the testing equivalent of `tokio::main`.
    // It also spares you from having to specify the `#[test]` attribute.
    //
    // You can inspect what code gets generated using
    // `cargo expand --test health_check` (<- name of the file)
    #[tokio::test]
    async fn health_check_works() {
        // Arrange
        spawn_app().await.expect("Failed to spawn our app.");
    
        // We need to bring it `reqwest`
        // to perform HTTP requests against our application.
        let client = reqwest::Client::new();
    
        // Act
        let response = client
            .get("http://127.0.0.1:8000/health_check")
            .send()
            .await
            .expect("Failed to execute request");
    
        // Assert
        assert!(response.status().is_success());
        assert_eq!(Some(0), response.content_length());
    }
    
    // Launch our app in the background somehow ~somehow~
    async fn spawn_app() -> Result<(), std::io::Error> {
        zero2prod::run().await
    }

&#x200B;

    //! lib.rs
    
    use actix_web::{web, App, HttpResponse, HttpServer, Responder};
    
    async fn health_check() -> impl Responder {
        HttpResponse::Ok().finish()
    }
    
    pub async fn run() -> std::io::Result<()> {
        HttpServer::new(|| App::new().route("/health_check", web::get().to(health_check)))
            .bind("127.0.0.1:8080")?
            .run()
            .await
    }

&#x200B;

    [package]
    name = "zero2prod"
    version = "0.1.0"
    edition = "2021"
    
    # See more keys and their definitions at https://doc.rust-lang.org/cargo/reference/manifest.html
    
    [lib]
    # We could use any path here, but we are following the community convention
    # We could specify a library name using the `name` field. If unspecified,
    # cargo will default to `package.name`, which is what we want.
    path = "src/lib.rs"
    
    [[bin]]
    name = "zero2prod"
    path = "src/main.rs"
    
    [dependencies]
    actix-web = "4"
    tokio = { version = "1", features = ["macros", "rt-multi-thread"] }
    
    [dev-dependencies]
    reqwest = "0.11"
    

&#x200B;

---

### Post 161
**r/learnrust** · score=4 · comments=3 · upvote_ratio=1.00 · age=1048d · [permalink](https://reddit.com/r/learnrust/comments/14z7w7h/how_do_i_load_a_file/)

**How do I load a file?**

I want to load an external index.html file in `axum`.

```rust
use axum::{
    response::{Html, IntoResponse},
    routing::get,
    Router,
};
use std::{fs, net::SocketAddr};

#[tokio::main]
async fn main() {
    let app = Router::new().route("/", get(root));
    let addr = SocketAddr::from(([0, 0, 0, 0], 3000));
    axum::Server::bind(&addr)
        .serve(app.into_make_service())
        .await
        .unwrap();
}

async fn root() -> impl IntoResponse {
    match fs::read_to_string("frontend/index.html") {
        Ok(content) => Html(content),
        Err(e) => Html(format!("Error : {}", e)),
    }
}
```

If you specify `index.html` in `fs::read_to_string` code, it will read it. However, if you set a subpath like `frontend/index.html`, the file cannot be read. How do I load the file if there is a subpath?

---

### Post 162
**r/learnrust** · score=4 · comments=3 · upvote_ratio=0.76 · age=1064d · [permalink](https://reddit.com/r/learnrust/comments/14ljfp2/mocking_function_from_another_crate/)

**Mocking function from another crate**

Hello,

I have created a new workspace with 2 crates: a web server and a Kafka library.

My web server is waiting for an HTTP POST request, extracting the field "hostname" from the JSON payload, and writing it to Kafka using my Kafka library.

Here is the main function:

```rust
async fn handler(Json(payload): Json<Host>) -> (StatusCode, Json<Host>) {
    let host = Host {
        hostname: payload.hostname,
    };
    info!("request from {}", host.hostname);
    match produce(Topic::Servers, host.hostname.as_str(), "server1").await {
        Ok(_) => (StatusCode::CREATED, Json(host)),
        Err(_) => (StatusCode::INTERNAL_SERVER_ERROR, Json(host)),
    }
}
```

Here is my Kafka produce function signature:

```rust
pub async fn produce(topic: Topic, message: &str, key: &str) -> Result<()> {
    // return Ok(()) if everything is fine
    // or and error if a problem is detected (kafka unavaible)
}
```

I want to test my handler function (and after that, the produce function). So I copied and adapted the  [axum example](https://github.com/tokio-rs/axum/blob/main/examples/testing/src/main.rs#L86-L108)):

```rust
    #[tokio::test]
    async fn post_json_ok() {
        let app = app();

        let response = app
            .oneshot(
                Request::builder()
                    .method(http::Method::POST)
                    .uri("/")
                    .header(http::header::CONTENT_TYPE, mime::APPLICATION_JSON.as_ref())
                    .body(Body::from(
                        serde_json::to_vec(&json!({"hostname": "example.com"})).unwrap(),
                    ))
                    .unwrap(),
            )
            .await
            .unwrap();

        assert_eq!(response.status(), StatusCode::CREATED);

        let body = hyper::body::to_bytes(response.into_body()).await.unwrap();
        let body: Value = serde_json::from_slice(&body).unwrap();
        assert_eq!(body, json!({ "hostname": "example.com" }));
    }
```

As you can guess, the test passes when the Kafka server is available and fails when it's down.

My idea was to mock the produce function and force the result to Ok(()) or an error, so I can write two test functions.

I found the crate [mockall](https://docs.rs/mockall/latest/mockall/) but I don't really understand how to use it to mock my function.

Thanks

---

### Post 163
**r/learnrust** · score=4 · comments=3 · upvote_ratio=0.75 · age=1099d · [permalink](https://reddit.com/r/learnrust/comments/13qm8yh/strcut_initialization_with_async_fields/)

**Strcut initialization with async fields**

Let's say that I have a statement like below:

```rust
SearchResult {
    data: my_function().await?,
    meta: my_meta_function().await?,
}
```

Will the two async functions run concurrently like `tokio::join!` to initialize struct at once or they will run one-by-one initializing each field in order?

---

### Post 164
**r/learnrust** · score=3 · comments=9 · upvote_ratio=1.00 · age=1824d · [permalink](https://reddit.com/r/learnrust/comments/nntm4z/how_to_iterate_over_directories_with_tokiofs/)

**How to iterate over directories with tokio::fs using async patterns**

I've got a number of little rust projects on the go to try and learn the language better, but based on what I normally do in other languages I'm most interested in async use-cases.

  
I've been slowly trying to work through what seems like a relatively small problem - walking a directory tree using tokio in an async manner printing paths. I'm somewhat ignoring the question of if this is useful as a thing in itself, and just using it as a way to explore problems and learn -  
\- it doesn't require much code or explanation  
\- anyone can replicate it  
\- it seems like it touches on some fairly foundational issues that you have to understand  
... essentially it's almost a self-designed async rustlings problem for myself.  


However, I'm a bit stuck, and I'd really appreciate if someone would help me work through the problem and offer some guidance or an example implementation for me to read and try to understand.

  
The first implementation was a standard fs (non-async) implementation, and was relatively easy.  
The second implementation used tokio, and just liberally scattered awaits all over the place. Still not what was intended, but helped me to get a feel for it and identify the places that have async behavior in the tokio::fs api.  


My third implementation is intended to be "fully async".  


So, I'll just work it through out loud -

Essentially, we mainly have readdir, next entry, and metadata functions that I think require async handling. We want them to run concurrently, so we really need to push the Futures into a collection and wait for the first one that is ready.

Problem 1 - what's the first one that's ready? ->  
use select\_all

  
Problem 2 - select\_all requires an iterator of futures, but we have 3 different types of future ->  
use an enum to discriminate, but now we need to implement Future for the enum (and maybe Unpin?). In order to implement Future, we also need an output type, which would need to be another enum to discriminate the results.  


We then implement poll:

 `pub fn` [`poll`](https://doc.rust-lang.org/std/future/trait.Future.html#tymethod.poll)`(self:` [`Pin`](https://doc.rust-lang.org/std/pin/struct.Pin.html)`<`[`&mut` ](https://doc.rust-lang.org/std/primitive.reference.html)`Self>, cx: &mut` [`Context`](https://doc.rust-lang.org/std/task/struct.Context.html)`<'_>) ->` [`Poll`](https://doc.rust-lang.org/std/task/enum.Poll.html)`<Self::`[`Output`](https://doc.rust-lang.org/std/future/trait.Future.html#associatedtype.Output)`>` 

such that the first enum will result in the second enum as the output type.

The poll implementation mostly has to pass down to the poll implementations of the Futures that we get back from the original calls to poll (mostly just match the enum variations, map the output and wrap it in the output enum version that corresponds to the future.

This is sort of where I've gotten to trying to do this:

 https://play.rust-lang.org/?version=stable&mode=debug&edition=2018&gist=05ebf60ef264ada5fba592064b4fdd71

---

### Post 165
**r/learnrust** · score=3 · comments=2 · upvote_ratio=0.67 · age=199d · [permalink](https://reddit.com/r/learnrust/comments/1oseidb/how_night_core_worker_uses_rust_and_firecracker/)

**How Night Core Worker Uses Rust and Firecracker to Run Verified WebAssembly Modules in Isolated MicroVMs**

This walkthrough explains how the Firecracker backend in Night Core Worker (v39) lets Rust code securely run WebAssembly (WASM) modules inside microVMs, while verifying every module cryptographically before execution.

The goal is to combine Rust’s safety guarantees with hardware-level isolation and reproducible proofs. Every WASM module that runs through the system is digitally signed (Ed25519), hashed (SHA-256), and then executed in a Firecracker microVM. All actions are recorded in HTML and JSON proof logs for full transparency.

1. Architectural Overview

nightcore CLI (main.rs)
      ↓
firecracker_adapter.rs
      ↓
Firecracker MicroVM (guest WASI)
      ↓
tenant.wasm → verified and executed

Each part has a specific role:

- main.rs — parses commands (run, verify, sign, etc.) and dispatches the selected backend (Wasmtime or Firecracker).
- firecracker_adapter.rs — handles the lifecycle of each microVM:
  1. Builds a temporary root filesystem and inserts the verified .wasm.
  2. Launches Firecracker with a lightweight JSON config.
  3. Executes the WASM module under WASI in the guest environment.
  4. Collects stdout/stderr and timing data.
  5. Destroys the microVM once execution completes.

This pattern mirrors a multi-tenant orchestration model, where each tenant represents an independent workload.

2. Why Firecracker?

Wasmtime and WASI already provide strong sandboxing, but they share the same host kernel. Firecracker adds a hardware virtualization boundary, ensuring that if one module crashes or behaves unpredictably, it can’t affect another.

The trade-off is startup cost vs. security: microVMs are slower to spin up than pure WASI instances, but they guarantee stronger isolation for untrusted workloads. This makes the design ideal for cloud, CI/CD, or multi-tenant systems where reproducibility and integrity are more valuable than speed.

3. Setting Up the Environment

Clone and build the project:

git clone https://github.com/xnfinite/nightcore-worker.git
cd nightcore-worker
cargo +nightly build

Install Firecracker v1.9.0+:

mkdir firecracker_assets && cd firecracker_assets
curl -LO https://github.com/firecracker-microvm/firecracker/releases/download/v1.9.0/firecracker-v1.9.0-x86_64.tgz
tar -xzf firecracker-v1.9.0-x86_64.tgz
cd ..

Create a minimal Firecracker configuration:

{
  "boot-source": {
    "kernel_image_path": "vmlinux.bin",
    "boot_args": "console=ttyS0 reboot=k panic=1 pci=off"
  },
  "drives": [
    {
      "drive_id": "rootfs",
      "path_on_host": "rootfs.ext4",
      "is_root_device": true,
      "is_read_only": false
    }
  ],
  "machine-config": { "vcpu_count": 1, "mem_size_mib": 128 }
}

4. Signing and Verifying WASM Modules

Night Core Worker treats every module as untrusted until proven valid. The signing process uses ed25519-dalek to generate digital signatures, paired with a SHA-256 integrity hash.

cargo +nightly run -- sign --dir modules/tenantA-hello --key keys/maintainers/admin1.key

The command creates:
- module.sig → Ed25519 signature
- module.sha256 → hash for integrity verification
- pubkey.b64 → base64-encoded public key

During execution, these files are automatically validated before the module runs.

5. Running with the Firecracker Backend

Once modules are signed, run them in microVMs:

cargo +nightly run -- run --all --backend firecracker --vm-timeout 15

Each tenant follows the full lifecycle:
1. Verify Ed25519 signature and SHA-256 hash.
2. Mount the verified module inside its own Firecracker VM.
3. Execute under WASI guest.
4. Capture output, signature state, and timing.
5. Tear down the VM.

Logs are written to:
- logs/nightcore_proof.html – dashboard view of verified tenants
- logs/orchestration_report.json – raw JSON audit report

Example console output:

Verifying module signature and hash...
Verification passed.
Launching Firecracker microVM...
Output: Hello from Tenant A!
Shutting down microVM...

6. How Rust Makes This Possible

Rust’s ownership model ensures that state, memory, and lifecycle management stay predictable. By combining serde for structured data, tokio for asynchronous process handling, and sled for embedded proof storage, the project can track every execution without external databases or unsafe threading.

Core crates:
- ed25519-dalek → signing and verification
- sha2 → hashing
- serde / serde_json → proof serialization
- tokio → process spawning and async I/O
- sled → persistent proof ledger

7. Proof and Reproducibility

Every proof entry contains:
- Tenant name
- Backend type (Wasmtime or Firecracker)
- Signature status
- SHA-256 match result
- Timestamp and execution duration
- Exit code

Since all records are deterministic JSON + HTML outputs, they can be diffed across systems or audits to verify consistent results over time.

8. Practical Uses

- Cloud-native compute isolation – verifiable workloads in shared environments.
- Secure plugin systems – run untrusted WASM extensions with strong isolation.
- Compliance auditing – export verifiable logs for every execution cycle.

This combination of Rust + WASM + Firecracker provides a lightweight path toward verifiable compute — not just sandboxing, but full cryptographic assurance of what ran, when, and with what outcome.

Repository
https://github.com/xnfinite/nightcore-worker

MIT-licensed and open for inspection or contribution.


---

### Post 166
**r/learnrust** · score=3 · comments=16 · upvote_ratio=0.81 · age=576d · [permalink](https://reddit.com/r/learnrust/comments/1ge2040/why_is_this_code_not_actually_executing_in/)

**Why is this code not actually executing in parallel with Tokio?**

## EDIT 2

I refactrored my code to separate reading CSV files (I/O operations) into `spwan_blocking` threads and writing to the database into `spawn` threads. Both types of threads are now communicating messages with `tokio::sync::mpsc`. 

I haven't compared the performences with my previous code so I can't tell if it's faster or slower but at least there's no more bugs and I avoid loading the entire files in memory which is a huge improvement considering that I have a dozen of 500 MB files. I use very little RAM now. 

Thanks a lot for all your comments.

## Original post

I wrote the following code that saves CSV files into a PostgreSQL database. 
I made sure all 3 sample files I use for testing my program have different sizes to better see the parallelism, they are respectively 115, 137 and 145 MB.

```rust
#[tokio::main]
async fn main() -> Result<(), Box<dyn Error>> {
    let files_path = ["./resources/foos-2020.txt", "./resources/foos-2021.txt", "./resources/foos-2022.txt"].iter();
    let db_pool = get_pool().await?;

    let tasks: Vec<_> = files_path.map(move |path| {
        let pool = db_pool.clone();
        tokio::spawn(async move {
            save_file(path, pool).await?;
            Ok::<(), Box<dyn Error + Send + Sync>>(())
        })
    })
        .collect();

    for task in tasks {
        if let Err(e) = task.await? {
            eprintln!("{}", e);
        }
    }

    Ok(())
}

async fn save_file(file_path: &str, db_pool: PgPool) -> Result<(), Box<dyn Error + Send + Sync>> {
    let db_foos = {
        let csv_foos = read_foos(file_path).unwrap();
        csv_foos
            .iter()
            .map(|t| db::foo::Foo::new(t.to_owned()))
            .collect()
    };

    let pg_repository = PgRepository::new(db_pool);
    pg_repository.insert_foos(db_foos, file_path).await?;

    Ok(())
}

async fn get_pool() -> Result<PgPool, Box<dyn Error>> {
    let pool = PgPoolOptions::new()
        .max_connections(7) // random number (my CPU has 8 cores)
        .acquire_timeout(std::time::Duration::from_secs(100000))
        .connect("postgres://postgres:password@localhost:5432/foo")
        .await?;

    Ok(pool)
}
```

The `insert_foos` function is splitting the vector into chunks of 10,000 entries and for each chunk inserting entries in a transaction.

I don't think I need to show you the `read_foos` and `insert_foos` function. I believe my parallelism issue is in the code above. The only thing you need to know is I put some `println` in these functions to follow what is happening.

Here is the output 

```
./resources/foos-2020.txt: Reading foos from CSV file
./resources/foos-2021.txt: Reading foos from CSV file
./resources/foos-2022.txt: Reading foos from CSV file
./resources/foos-2020.txt: Reading foos from CSV file FINISHED
./resources/foos-2021.txt: Reading foos from CSV file FINISHED
./resources/foos-2022.txt: Reading foos from CSV file FINISHED
./resources/foos-2020.txt: Inserting 897422 foos -> 90 chunks
./resources/foos-2021.txt: Inserting 1063404 foos -> 107 chunks
./resources/foos-2022.txt: Inserting 1136551 foos -> 114 chunks
./resources/foos-2020.txt: Inserted 1/90 chunks (1%)
./resources/foos-2020.txt: Inserted 2/90 chunks (2%)
[...]
./resources/foos-2020.txt: Inserted 89/90 chunks (98%)
./resources/foos-2020.txt: Inserted 90/90 chunks (100%)
./resources/foos-2020.txt: Inserting 897422 foos FINISHED
./resources/foos-2021.txt: Inserted 2/107 chunks (1%)
./resources/foos-2021.txt: Inserted 3/107 chunks (2%)
[...]
./resources/foos-2021.txt: Inserted 106/107 chunks (99%)
./resources/foos-2021.txt: Inserted 107/107 chunks (100%)
./resources/foos-2021.txt: Inserting 1063404 foos FINISHED
./resources/foos-2022.txt: Inserted 1/114 chunks (0%)
./resources/foos-2022.txt: Inserted 2/114 chunks (1%)
[...]
./resources/foos-2022.txt: Inserted 113/114 chunks (99%)
./resources/foos-2022.txt: Inserted 114/114 chunks (100%)
./resources/foos-2022.txt: Inserting 1136551 foos FINISHED

```

As you can see, first weird thing is that all 3 CSV files are finished reading at the same time (before starting to insert them in the DB) even though they have different sizes (115, 137 and 145 MB).

Second problem, after reading all files, insertion in the database of entries from the first file is blocking the insertion of other entries. I don't understand why is it the case because this code is supposed to be executing in different threads and my database's pool has a maximum of 7 connections at the same time. Should be already plenty enough to insert entries from all 3 files at the same time...

Could you please explain me what is wrong with my code? I don't understand how to make true parralelism with Tokio.

Thanks a lot for your answers

## EDIT

Since it has been asked in a comment here is the rest of my code.

`csv_reader.rs`:

```rust
use std::fs::File;
use std::io;
use csv::ReaderBuilder;
use crate::csv::models::foo::Foo;

pub fn read_foos(file_path: &str) -> io::Result<Vec<Foo>> {
    println!("{file_path}: Reading foos from CSV file");

    let file = File::open(file_path)?;

    let reader = ReaderBuilder::new()
        .delimiter(b'|')
        .has_headers(true)
        .from_reader(file);

    let mut results: Vec<Foo> = vec![];

    let mut iter = reader.into_deserialize::<Foo>();

    while let Some(result) = iter.next() {
        match result {
            Ok(foo) => {
                results.push(foo);
            }
            Err(e) => {
                println!("{:?}", e);
            }
        }
    }

    println!("{file_path}: Reading foos from CSV file FINISHED");

    Ok(results)
}
```

`pg_repository.rs`:

```rust
use crate::db::foo::Foo;
use sqlx::{Error, Executor, PgPool, Postgres};
use std::sync::{Arc, Mutex};

#[derive(Clone)]
pub struct PgRepository {
    pool: PgPool,
}

impl PgRepository {
    pub fn new(pool: PgPool) -> Self {
        Self { pool }
    }

    pub async fn insert_foos<'t>(
        self,
        foos: Vec<Foo>,
        file_path: &str,
    ) -> Result<(), Error> {
        let chunks = foos.chunks(10_000);
        println!(
            "{file_path}: Inserting {} foos -> {} chunks",
            foos.len(),
            chunks.len()
        );

        let chunk_count: Arc<Mutex<usize>> = Arc::new(Mutex::new(0));
        let chunks_len = chunks.len();

        futures::future::try_join_all(chunks.map(|chunk| {
            let pg_repository = self.clone();
            let chunk_count = Arc::clone(&chunk_count);
            let chunks_len = chunks_len.clone();
            async move {
                let result = pg_repository.insert_foo_chunk(chunk).await;
                let mut chunk_count = chunk_count.lock().unwrap();
                *chunk_count += 1;
                let percentage = ((*chunk_count as f32 / chunks_len as f32) * 100.0) as usize;
                println!(
                    "{file_path}: Inserted {}/{} chunks ({}%)",
                    *chunk_count, chunks_len, percentage
                );
                result
            }
        }))
        .await?;

        println!(
            "{file_path}: Inserting {} foos FINISHED",
            foos.len()
        );

        Ok(())
    }

    async fn insert_foo_chunk(&self, chunk: &[Foo]) -> Result<(), Error> {
        let mut tx = self.pool.begin().await?;
        for foo in chunk {
            let _ = &self.insert_foo(&mut *tx, foo).await?;
        }
        tx.commit().await?;

        Ok(())
    }

    async fn insert_foo<'a, E>(&self, tx: E, foo: &Foo) -> Result<(), Error>
    where
        E: Executor<'a, Database = Postgres>,
    {
        let _result = sqlx::query(
            r#"INSERT INTO public.foo (bar) VALUES($1)"#)
            .bind(&foo.bar)
            .execute(tx).await
            .map_err(|e| {
                println!("{e}");
                dbg!(&foo);
                e
            })?;

        Ok(())
    }
}
```

---

### Post 167
**r/learnrust** · score=3 · comments=6 · upvote_ratio=0.81 · age=430d · [permalink](https://reddit.com/r/learnrust/comments/1ji9xwf/warning_this_is_held_across_an_await_point_why/)

**"warning: this * is held across an await point" - Why clippy warning and not compiler error?**

Considering the following example, there is a clippy warning about the RefCell borrow and the RwLock borrow but not the watch borrow. They all have the same deadlock scenario, but I guess clippy is just hard-coded to know that the first two are problematic but that check doesn't generalize:

    use std::cell::RefCell;
    use std::sync::RwLock;
    use std::time::Duration;
    use tokio::sync::watch;
    
    async fn ref_cell_across_await() {
        let cell = RefCell::new("RefCell".to_string());
        let borrow = cell.borrow_mut();
        tokio::time::sleep(Duration::from_millis(100)).await;
        println!("{:?}", borrow);
    }
    async fn rw_lock_across_await() {
        let cell = RwLock::new("RwLock".to_string());
        let borrow = cell.read().unwrap();
        tokio::time::sleep(Duration::from_millis(100)).await;
        println!("{:?}", borrow);
    }
    async fn watch_across_await() {
        let (_, rx) = watch::channel("watch".to_string());
        let borrow = rx.borrow();
        tokio::time::sleep(Duration::from_millis(100)).await;
        println!("{:?}", *borrow);
    }
    
    #[tokio::main]
    async fn main() {
        ref_cell_across_await().await;
        rw_lock_across_await().await;
        watch_across_await().await;
    }

[https://play.rust-lang.org/?version=stable&mode=debug&edition=2024&gist=1208f109694ad795f03965fe5ad571db](https://play.rust-lang.org/?version=stable&mode=debug&edition=2024&gist=1208f109694ad795f03965fe5ad571db)

This seems to me like the kind of situation where the borrowed reference should have a marker trait that indicates it is not safe across await. We have that sort of check with Send and Sync, so I'm curious why not here? Is there some reason why this marker doesn't exist?

---

### Post 168
**r/learnrust** · score=3 · comments=5 · upvote_ratio=1.00 · age=449d · [permalink](https://reddit.com/r/learnrust/comments/1j3qi2z/async_streaming_json_array_values/)

**Async streaming JSON array values**

EDIT: Solved. Some form of solution (no warranties) below.

I feel I have a fairly basic goal, but finding a solution is driving me bonkers. Looking for some example code or hints/tips.

Using:

* axum
* tokio

Goal:

* Receive a HTTP request routed by axum to start the process (temporary for testing)
* Async function spawns a couple of tokio tasks to run some HTTP calls concurrently
* Tasks call a HTTP API (using reqwest currently, but open) that returns an array of JSON objects, e.g. \`\[{ "name": "a"}, { "name": "b" }, { "name": "c" }\]\`
* Iterate over these JSON objects deserialized into structs one by one, i.e. I should be able to receive a 1tb JSON response without OOM
* Async processing the struct, at the moment just attempting to insert into a database

I initially tried serde\_json, but hit a wall mixing async types and serde\_json wanting std::io::Read. I got further playing with tokio-serde, but it seems to want to read the JSON token by token rather than providing a nice way to bind elements of an array to a struct.

I hope that is clear, my code currently is a mess of me headbutting keyboard and overly hoping GenAI will give me something useful if my Google-fu fails (hint: it just wastes my time and makes things up).

I'd imagine I could probably bash something out that uses the "token by token" approach to build a struct myself but I can't stop convincing myself there must be a library that already does what I'm after. I mean serde_json itself can streaming deserialize from a std::io::Read, I just want that but async.

-----------------------------------

Ok I got something working thanks to /u/Article_Used. Here's the [gist](https://gist.github.com/rust-play/caaed45b1386efcbde5725557ef48688) which is the same as the ugly reddit formatted blob here:

```rust
use bytes::Bytes;
use destream::{FromStream, SeqAccess};
use futures_util::{stream, StreamExt as FUStreamExt};
use tokio::sync::mpsc;

#[derive(Debug, Clone)]
struct Example {
    name: String,
    size: String,
}

impl FromStream for Example {
    type Context = mpsc::Sender<Example>;

    async fn from_stream<D: destream::de::Decoder>(context: Self::Context, decoder: &mut D) -> Result<Self, D::Error> {
        decoder.decode_any(ExampleVisitor { context }).await
    }
}

struct ExampleVisitor {
    context: mpsc::Sender<Example>
}

impl destream::de::Visitor for ExampleVisitor {
    type Value = Example;

    fn expecting() -> &'static str {
        "an Example"
    }

    async fn visit_map<A: destream::de::MapAccess>(self, mut access: A) -> Result<Self::Value, A::Error> {
        let mut example = Example{ name: "".to_string(), size: "".to_string() };
        while let Some(key) = access.next_key::<String>(()).await? {
            match key.as_str() {
                "name" => {
                    example.name = access.next_value::<String>(()).await?;
                },
                "size" => {
                    example.size = access.next_value::<String>(()).await?;
                },
                _ => {
                    println!("Unknown key: {}", key);
                }
            }
        }
        println!("Mapped example {:?}", example);
        self.context.send(example).await.unwrap();
        Ok(Example {
            name: "Invalid: This was streamed to the context.".to_string(),
            size: "Invalid: This was streamed to the context.".to_string(),
        })
    }

    async fn visit_seq<A: SeqAccess>(self, mut seq: A) -> Result<Self::Value, A::Error> {
        println!("visit_seq");
        loop {
            match seq.next_element::<Example>(self.context.clone()).await? {
                Some(example) => {
                    println!("Got example {:?}", example);
                }
                None => {
                    break;
                }
            }
        }
        Ok(Example {
            name: "Invalid: This was streamed to the context.".to_string(),
            size: "Invalid: This was streamed to the context.".to_string(),
        })
    }
}

#[tokio::main]
async fn main() {
    let example = r#"
    [
        { "name": "cartman", "size": "festively plump" },
        { "name": "rejected", "size": "fat and sassy" }
    ]
    "#;
    let stream = FUStreamExt::map(stream::iter(example.bytes().into_iter().clone()).chunks(10), Bytes::from);
    let (sender, mut receiver) = mpsc::channel::<Example>(32);

    tokio::spawn(async move {
        let example: Example = destream_json::decode(sender, stream).await.unwrap();
        println!("Done with useless example because I'm bad at rust: {:?}", example)
    });

    while let Some(example) = receiver.recv().await {
        println!("Received example from channel {:?}", example);
    }
}
```

- Made an example string and converted it to a iterator of bytes, hopefully mimicing what I'll be using in the request (haven't moved to the real code yet)
- Passed this through to the destream decoder
- Used a channel as the context for the decode which is passed through to the visitor
- Created visitors for the sequence (array I guess?) and the elements (map)
- When a map is complete and a struct is created the channel receives the value

Obviously there's a few dumb things in here I'll play with tidying up:
- I needed the FromStream to be implemented on something, that something needed to match the visitor, so my visitor that isn't intended to be used sync now returns a struct that is ignored
- Probably some "less optimal" ways to write specific bits because my rust knowledge is non existent

It would be nice if destream generated some of this for me with a derive. Feels like every implementation would be similar. Maybe that's easier said than done because of the way the context works.

Anyway, hope that helps someone one day, or at least points you in the right direction!

---

### Post 169
**r/learnrust** · score=3 · comments=8 · upvote_ratio=0.81 · age=507d · [permalink](https://reddit.com/r/learnrust/comments/1huelsk/usize_not_getting_sent_correctly_via_tcp_socket/)

**usize not getting sent correctly via TCP socket from tokio**

I don't know if this is a Rust/tokio specific error, but i'm having an issue with how usize is being converted into bytes and sent via the network.

This is the function that reads from the server:

    pub async fn read_from_server(conn: Arc<ServerConn>) -> Result<Vec<Option<Request>>> {
        let mut r = conn.r.lock().await;
    
        let mut buf = [0u8; 4096];
        let n: u64 = r.read(&mut buf).await?.try_into()?;
        let mut requests: Vec<Option<Request>> = vec![];
        println!("{}", String::from_utf8_lossy(&buf));
    
        let mut cursor = Cursor::new(&buf);
        while cursor.position() <= n {
            let mut len_buf = [0u8; 8];
    
            AsyncReadExt::read_exact(&mut cursor, &mut len_buf).await?;
    
            // Just for debugging purposes
            println!(
                "{:8b}{:8b}{:8b}{:8b}{:8b}{:8b}{:8b}{:8b}",
                len_buf[0],
                len_buf[1],
                len_buf[2],
                len_buf[3],
                len_buf[4],
                len_buf[5],
                len_buf[6],
                len_buf[7]
            );
            let conv_n = u64::from_be_bytes(len_buf);
            let expected_n: usize = conv_n.try_into()?;
            if expected_n == 0 {
                break;
            }
    
            dbg!(conv_n, expected_n);
    
            if expected_n > 1024 {
                println!("Received a HUGE packet! ({expected_n} bytes)");
                continue;
            }
    
            let mut buf = vec![0u8; expected_n];
            let actual_n = AsyncReadExt::read_exact(&mut cursor, &mut buf).await?;
    
            if actual_n == 0 {
                break;
            }
    
            if actual_n != expected_n {
                bail!("actual_n ({actual_n}) != expected_n ({expected_n})")
            }
    
            requests.push(rmp_serde::from_slice(&buf).ok());
        }
    
        Ok(requests)
    }

and this is the function to send a request:

        pub async fn send_request(&self, request: Request) -> Result<()> {
            let w_locked = self.w.clone();
            let mut w = w_locked.lock().await;
    
            let mut buf = Vec::new();
            request.serialize(&mut Serializer::new(&mut buf))?;
    
            let conv_len = buf.len().try_into()?;
            dbg!(buf.len());
            dbg!(conv_len);
            w.write_u64(conv_len).await?;
    
            // Just for debugging purposes
            let mut len_buf = Vec::new();
            len_buf.write_u64(conv_len).await?;
    
            println!(
                "{:8b}{:8b}{:8b}{:8b}{:8b}{:8b}{:8b}{:8b}",
                len_buf[0],
                len_buf[1],
                len_buf[2],
                len_buf[3],
                len_buf[4],
                len_buf[5],
                len_buf[6],
                len_buf[7]
            );
    
            w.write_all(&buf).await?;
            w.flush().await?;
    
            Ok(())
        }

Request btw is a struct containing an enum which gets serialized and deserialized.

The issue is that it's supposed to send the length of the serialized request + the serialized request.

But then the Client, sometimes, receives correct data but corrupted lengths (see picture)

I have no idea what may be causing this.

https://preview.redd.it/crwv6tn968be1.png?width=2940&format=png&auto=webp&s=8efcde5cb42040132db0802545a91092e6752577

https://preview.redd.it/u78yrsn968be1.png?width=2940&format=png&auto=webp&s=4068ed6ea52f049275f0470255f5b8e4e70eda79

Also, if anybody knows how i can make sure that requests are always sent one by one, instead of being "grouped together", so i don't have to deal with packetization.. that would be great



---

### Post 170
**r/learnrust** · score=3 · comments=3 · upvote_ratio=0.81 · age=441d · [permalink](https://reddit.com/r/learnrust/comments/1j9j3iw/enum_dispatch_and_e0308/)

**Enum Dispatch and E0308**

Hi everyone. I've noticed something interesting while implementing the enum-dispatch pattern. It works fine with async functions. The compiler understands that all dispatch branches return the same type. However, when I try to de-sugar the async functions in the trait into functions that return something implementing a Future, I'm running into `error[E0308]: `match` arms have incompatible types`.

Has anyone else encountered this? Thank you in advance.

With `async`/`await` keywords:

https://play.rust-lang.org/?version=stable&mode=debug&edition=2024&gist=f48ab8043f57838de55d6f1b3143c039

```rust
#[tokio::main]
async fn main() {
    let s = Engine::Google(Google);
    let r = s.search().await;
    println!("{r}");
    
    let s = Engine::Bing(Bing);
    let r = s.search().await;
    println!("{r}");
}

trait Search {
    async fn search(&self) -> String;
}

enum Engine {
    Google(Google),
    Bing(Bing),
}

impl Search for Engine {
    async fn search(&self) -> String {
        match self {
            Self::Google(g) => g.search().await,
            Self::Bing(b) => b.search().await,
        }
    }
}

struct Google;

impl Search for Google {
    async fn search(&self) -> String {
        // make request...
        "Google's results".into()
    }
}

struct Bing;

impl Search for Bing {
    async fn search(&self) -> String {
        // make request...
        "Bing's results".into()
    }
}
```

With `impl Futute<Output = T>` syntax:

https://play.rust-lang.org/?version=stable&mode=debug&edition=2024&gist=e77dc9dd86022dc2628d3a9e356012a9

```rust
#[tokio::main]
async fn main() {
    let s = Engine::Google(Google);
    let r = s.search().await;
    println!("{r}");
    
    let s = Engine::Bing(Bing);
    let r = s.search().await;
    println!("{r}");
}

trait Search {
    fn search(&self) -> impl Future<Output = String>;
}

enum Engine {
    Google(Google),
    Bing(Bing),
}

impl Search for Engine {
    fn search(&self) -> impl Future<Output = String> {
        match self {
            Self::Google(g) => g.search(),
            Self::Bing(b) => b.search(),
        }
    }
}

struct Google;

impl Search for Google {
    fn search(&self) -> impl Future<Output = String> {
        async {
            // make request...
            "Google's results".into()
        }
        
    }
}

struct Bing;

impl Search for Bing {
    fn search(&self) -> impl Future<Output = String> {
        async {
            // make request...
            "Bing's results".into()
        }
    }
}
```

And this causes the below error:

```rust
   Compiling playground v0.0.1 (/playground)
error[E0308]: `match` arms have incompatible types
  --> src/main.rs:25:30
   |
23 | /         match self {
24 | |             Self::Google(g) => g.search(),
   | |                                ---------- this is found to be of type `impl Future<Output = String>`
25 | |             Self::Bing(b) => b.search(),
   | |                              ^^^^^^^^^^ expected future, found a different future
26 | |         }
   | |_________- `match` arms have incompatible types
...
33 |       fn search(&self) -> impl Future<Output = String> {
   |                           ---------------------------- the expected future
...
45 |       fn search(&self) -> impl Future<Output = String> {
   |                           ---------------------------- the found future
   |
   = note: distinct uses of `impl Trait` result in different opaque types
help: consider `await`ing on both `Future`s
   |
24 ~             Self::Google(g) => g.search().await,
25 ~             Self::Bing(b) => b.search().await,
   |
help: you could change the return type to be a boxed trait object
   |
22 |     fn search(&self) -> Box<dyn Future<Output = String>> {
   |                         ~~~~~~~                        +
help: if you change the return type to expect trait objects, box the returned expressions
   |
24 ~             Self::Google(g) => Box::new(g.search()),
25 ~             Self::Bing(b) => Box::new(b.search()),
   |

For more information about this error, try `rustc --explain E0308`.
error: could not compile `playground` (bin "playground") due to 1 previous error
```

---

### Post 171
**r/learnrust** · score=3 · comments=5 · upvote_ratio=1.00 · age=751d · [permalink](https://reddit.com/r/learnrust/comments/1cm0hff/axum_tracinginstrument_sqlx_zero_to_production_in/)

**Axum + tracing::Instrument + sqlx (Zero to Production in Rust 2e)**

Hello,

**Solved see below**

I am going through the book, which has been fun so far. Using axum as a way to force myself to read official docs more. However, I ran into a snag in Section 4.5.4 - Instrumenting Futures. My understanding is that I could add a `tracing::info_span!(/*...*/)` to the `.instrument` method and on success it would show up in the logs.

If you want more context on the code my [repo](https://github.com/ddkn/zero2prod_axum) is public. The current changes are not inplace in `src/routes/subscriptions.rs` below.

Am I doing something wrong? Or misunderstanding how `tracing::Instrument` works? Unless it works differently in actix\_web, which the book uses.

Appreciate any feedback!

**NB** I am compiling sqlx with runtime-tokio, rustls and *sqlite*, so unless sqilite is supressing the issue when compared to postgres, I am unaware.

# Relevant bits

    // startup.rs
    // snip
    pub fn app(pool: SqlitePool) -> Router {
        // Define single routes for now
    
        Router::new()
            .route(
                "/",
                get(|| async {
                    "Welcome to an Axum Zero to Production implementation!\n"
                }),
            )
            .route("/health_check", get(health_check))
            .route("/subscriptions", post(subscriptions))
            .layer(Extension(pool))
            .layer(TraceLayer::new_for_http().make_span_with(
                |request: &Request<_>| {
                    let request_id = uuid::Uuid::new_v4().to_string();
    
                    tracing::span!(
                        Level::DEBUG,
                        "request",
                        %request_id,
                        method = ?request.method(),
                        uri = %request.uri(),
                        version = ?request.version(),
                    )
                },
            ))
    }
    // end snip

The route snippet,

    // subscriptions.rs
    // snip
    pub async fn subscriptions(
        Extension(pool): Extension<SqlitePool>,
        Form(sign_up): Form<SignUp>,
    ) -> impl IntoResponse {
        let uuid = Uuid::new_v4().to_string();
        let current_time = get_current_utc_timestamp();
    
        let request_span = tracing::info_span!(
            "add_new_subscriber",
            subscriber_email = %sign_up.email,
            subscriber_name = %sign_up.name,
        );
    
        let _request_span_guard = request_span.enter();
    
        let query_span =
            tracing::info_span!("Saving new subscriber details into database");
    
        match sqlx::query!(
            r#"
            INSERT INTO subscriptions (id, email, name, subscribed_at)
            VALUES ($1, $2, $3, $4)
            "#,
            uuid,
            sign_up.email,
            sign_up.name,
            current_time
        )
        .execute(&pool)
        .instrument(query_span)
        .await
        {
            Ok(_) => {
                // NOTE: If this is not here no logs show up, where I expect logs to 
                // show up from the instrument call (unless I am mistaken?) 
                // tracing::info!("Saving new subscriber details into database.");
                StatusCode::OK 
            },
            Err(e) => {
                tracing::error!("Failed to execute query {:?}", e);
                StatusCode::SERVICE_UNAVAILABLE
            }
        }
    }
    // end snip

# Logs

Calling,

    curl -v localhost:9000 -X POST -d "email=example@example.com&name=example"

Gives the following output from the server,

    2024-05-07T01:37:17.726187Z  INFO zero2prod_axum: Listening on 9000
    2024-05-07T01:54:54.764437Z DEBUG request{request_id=5d46158d-0eae-43d1-9f5d-511e0e912f8a method=POST uri=/subscriptions version=HTTP/1.1}: tower_http::trace::on_request: started processing request
    2024-05-07T01:54:54.779755Z DEBUG request{request_id=5d46158d-0eae-43d1-9f5d-511e0e912f8a method=POST uri=/subscriptions version=HTTP/1.1}: tower_http::trace::on_response: finished processing request latency=15 ms status=200

If the commented line is uncommented, we see the additional line between the two `DEBUG` statements,

    2024-05-07T01:54:54.779627Z  INFO request{request_id=5d46158d-0eae-43d1-9f5d-511e0e912f8a method=POST uri=/subscriptions version=HTTP/1.1}: zero2prod_axum::routes::subscriptions: Saving new subscriber details into database.

*Edit*

Oh man I made a dumb mistake. I was running
```
RUST_LOG=trace; cargo watch -x check -x test -x run
```
I wasn't paying attention that I had a **semi-colon** in between, which was not causing `RUST_LOG` to be seen by `cargo`.
```
RUST_LOG=trace cargo watch -x check -x test -x run
```
which now outputs the Spans as traces in the DEBUG output. 

Thanks u/kinoshitajona for at least clarifying that Spans don't create logs on their own. I was a bit confused and must have glossed over them in the book. As I was assuming the `.instrument` was creating the event which in my mind would trigger a log.

---

### Post 172
**r/learnrust** · score=3 · comments=3 · upvote_ratio=1.00 · age=700d · [permalink](https://reddit.com/r/learnrust/comments/1doyvbp/using_octocrab_crate/)

**using octocrab crate**

Hey there, I'm new to rust and I'm trying to octocrab crate to list the releases of a repository.

    use octocrab::Octocrab;
    
    #[tokio::main]
    async fn main() -> octocrab::Result<()> {
        let token = std::env::var("GITHUB_TOKEN").expect("GITHUB_TOKEN env variable is required");
    
        let octocrab = Octocrab::builder().personal_token(token).build()?;
    
        let rlz = octocrab
            .repos("rust-lang", "rust")
            .releases()
            .list()
            .send()
            .await?;
    
        println!("{}", rlz.);

Ok(())

}

  
From my side, where I"m not sure is what should I use after \`rlz.\` in the last println! line? I looked at the underlying type and it's of type Page<T> and I want to operate on \`Release\` type. 

In here, I'm basically confused on usage here and a lot of thoughts are going in my head. Should I use iterators or use unwrap or something else? Any guidance would be helpful. 

---

### Post 173
**r/learnrust** · score=3 · comments=1 · upvote_ratio=0.71 · age=826d · [permalink](https://reddit.com/r/learnrust/comments/1awhkj5/what_is_the_idiomatic_way_to_rewrite_some/)

**What is the idiomatic way to rewrite some standard JS lambda code in Rust?**

Let's say I have the following JS code:

```js
exports.handler = async function (event, context, callback) {
    const authorizer_context = event.requestContext.authorizer;
    const field1 = authorizer_context.field1;
    const field2 = authorizer_context.field2;
    
        let requestBody
        if (event.isBase64Encoded) {
            const bodyBuffer = Buffer.from(event.body, 'base64')
            requestBody = JSON.parse(bodyBuffer.toString('utf-8'))
        } else {
            requestBody = JSON.parse(event.body)
        }

       // Change requestBody to responseBody based on field1 and field2

        const response = {
                "isBase64Encoded": false,
                "statusCode": 200,
                "body": JSON.stringify(responseBody),
                "headers": {
                    'Access-Control-Allow-Origin': '*',
                    'some-header': field1,
                }
        }

    callback(null, response)
}
```

I have the following Rust conversion using Axum `0.6.x`:


```rust
// required imports

#[tokio::main]
async fn main() -> Result<(), Box<dyn Error + Send + Sync>> {
    let cors = CorsLayer::new().allow_origin(Any);

    let state = Arc::new(AppState::new().await?);
    let app = Router::new()
        .route("/endpoint", post(my_fn))
        .layer(cors)
        .with_state(state);

    run(app).await
}

#[derive(Debug, Serialize, Deserialize)]
pub struct SomeRequest {
    body: String,
}

#[derive(Deserialize, Serialize, Debug)]
pub struct SomeResponse {
    pub body: String,
    pub headers: HeaderMap,
}

impl IntoResponse for SomeResponse {
    fn into_response(self) -> Response<String> {
        let mut response: Response<String> = Response::default();
        *response.headers_mut() = self.headers;
        *response.body_mut().push_str(&self.body);
        response
    }
}

pub async fn my_fn(
    State(state): State<Arc<AppState>>,
    field1: ExtractField1,
    field2: ExtractField2,
    Json(event): Json<SomeRequest>,
) -> Result<SomeResponse> {
     // Change event body based on ExtractField1 and ExtractField2
       
    let mut headers = HeaderMap::new();

    headers.insert(
        "some-header",
        field1.0,
    );
    
    Ok(SessionCreateResponse { body: event.body, headers })
}

macro_rules! from_request_parts {
    ($($struct:ident, $item:expr)*) => {
        $(
            #[async_trait]
            impl<S> FromRequestParts<S> for $struct
                where
                S: Send + Sync,
            {
                type Rejection = SomeError;

                async fn from_request_parts(parts: &mut Parts, _state: &S) -> Result<Self, Self::Rejection> {
                    let request_context = parts
                        .extensions
                        .get::<RequestContext>()
                        .ok_or(SomeError::AuthorizerContextNotFound)?;

                    const ITEM: &str = $item;

                    let item_value = match request_context {
                        RequestContext::ApiGatewayV1(context) => context
                            .authorizer
                            .get(ITEM)
                            .ok_or(SomeError::AuthorizerContextNotFound),
                        RequestContext::ApiGatewayV2(context) => context
                            .authorizer
                            .as_ref()
                            .and_then(|authorizer| authorizer.lambda.get(ITEM))
                            .ok_or(SomeError::AuthorizerContextNotFound),
                        RequestContext::WebSocket(context) => context
                            .authorizer
                            .as_ref()
                            .and_then(|authorizer| authorizer.get(ITEM))
                            .ok_or(SomeError::AuthorizerContextNotFound),
                        RequestContext::Alb(_) => Err(SomeError::AuthorizerContextNotFound),
                    }?;

                    if let serde_json::Value::String(item_string) = item_value {
                        let item = item_string.to_string();
                        Ok(Self(item))
                    } else {
                        warn!("{} is not a string", ITEM);
                        Err(SomeError::AuthorizerContextNotFound)
                    }
                }
            }
        )*
    }
}

#[derive(Deserialize, Serialize, Debug, Clone)]
pub struct ExtractField1(pub(crate) String);

#[derive(Deserialize, Serialize, Debug, Clone)]
pub struct ExtractField2(pub(crate) String);

from_request_parts!(
    ExtractField1, "field1"
    ExtractField2, "field2"
);
```

Is there a better way to rewrite this? Can I include `field1/2` in RequestBody itself or just keep the header as part of the struct instead of making `IntoResponse` ? Do I need to specify `isBase64Encoded` or is it automatically handled, both for reading and writing?

---

### Post 174
**r/learnrust** · score=3 · comments=11 · upvote_ratio=0.71 · age=1208d · [permalink](https://reddit.com/r/learnrust/comments/10ti6nj/why_does_wrapping_the_mutex_in_a_struct_work/)

**Why does wrapping the Mutex in a struct work?**

I’m a junior software engineer and my senior helped me get a ticket over the line yesterday. It involved enforcing authorization rules in a transaction processor, bootstrapping the object executing the check, and then doing a whole bunch of stuff to set up the check for each transaction. The executor’s check method needed a `&mut` because it needed to be mutated with input data each time the check is called. And so I started off wrapping the object itself in `Arc<Mutex<…>>` and passing that into the TP and its processing methods to where I wanted the checks to take place. In a casual chat with my senior I showed him where I was at with the ticket and he pointed out that the reason Rust Analyzer was screaming red all over my screen was because I needed to wrap my executor object in a struct with the executor as a field on it wrapped in `Arc<tokio::sync::Mutex<…>>`. That way I could create a wrapper execution method that gets the field `as_ref().lock().await.borrow_mut().call_wrapped_object’s_execution_method().await`. The return signature and input fields (except for the `&mut self`, which could now `&self` on the wrapper method) for the wrapper’s method could that way be identical to that of the wrapped object. And that got me over the line.
I realize this is all pretty hard to read, but as someone for whom Rust is their first programming language (apart from 6 months of Python before I switched) and still within my first two years of programming from scratch, I just don’t get why what I just described works. I see in the `Mutex` docs that what I just tried to describe is a common pattern, but I’m looking for help really understanding the underlying theory. My senior is brilliant but not great at explaining what he knows.

```rust
pub struct Checker {
    check_object: CheckerThatNeedsToBeMutableFromALibrary,
}

impl Checker {
    async fn check(&mut self, stuff_to_check: &Stuff) -> Result<bool, AnError> {
        Ok(logic_that_requires_a_mutable_reference_to_check_object's_methods)
    }
}

pub struct CheckerWrapper {
    checker: Arc<tokio::sync::Mutex<Checker>>,
}

impl CheckerWrapper {
    async fn check(&self, stuff_to_check: &Stuff) -> Result<bool, AnError> {
        self.checker
            .as_ref()
            .lock()
            .await
            .borrow_mut()
            .check(stuff_to_check)
            .await
    }
}
```

---

### Post 175
**r/learnrust** · score=3 · comments=4 · upvote_ratio=0.81 · age=1337d · [permalink](https://reddit.com/r/learnrust/comments/xqhhxv/get_properties_from_a_api_call/)

**Get properties from a API call**

Hi there!

I'm learning rust and i have a problem that i don't understand. 

I'm building a small weather app with the openweathermap api. 

This is the response from the api:

    {
      "lat": 64.3293,
      "lon": 15.7146,
      "timezone": "Europe/Stockholm",
      "timezone_offset": 7200,
      "current": {
        "dt": 1664382575,
        "sunrise": 1664340999,
        "sunset": 1664383140,
        "temp": 6.9,
        "feels_like": 6.17,
        "pressure": 1013,
        "humidity": 95,
        "dew_point": 6.16,
        "uvi": 0,
        "clouds": 100,
        "visibility": 10000,
        "wind_speed": 1.45,
        "wind_deg": 69,
        "wind_gust": 4.06,
        "weather": [
          {
            "id": 804,
            "main": "Clouds",
            "description": "overcast clouds",
            "icon": "04d"
          }
        ]
      }
    }

I want to get the temp property. So i assume that a should solve it with a Hashmap to "step-in" to the \*current\* object. But i get this error:  `Error("invalid type: sequence, expected a f32")`. As you can see i'm using the Todo struct where i'm trying to use the Hashmap.

This is my code:

    #[derive(Debug, Deserialize, Serialize)]
    struct Todo {
        // #[serde(rename = "name")]
        timezone: String,
        current: HashMap<String, f32>,
    }
    
    #[derive(Debug, Deserialize, Serialize)]
    struct Obj {
        temp: String,
    }
    
    #[tauri::command]
    fn get_data(city: String) -> Todo {
        let todo = get_weather(city).expect("error while getting data");
        todo
    }
    
    #[tokio::main]
    async fn get_weather(city: String) -> Result<Todo> {
        const LAT: &str = "64.3293321993511";
        const LON: &str = "15.71462431066531";
        const API: &str = "8e4904d074949fb1ae7d158b04961660";
        let url = format!("https://api.openweathermap.org/data/3.0/onecall?lat={}&lon={}&appid={}&units=metric", LAT, LON, API);
    
        let client = reqwest::Client::new()
            .get(url)
            .send()
            .await?
            .json::<Todo>()
            .await?;
    
        let v: Vec<&Todo> = std::iter::once(&client).collect();
        println!("{:#?}", v);
        println!("{}", city);
        Ok(client)
    }
    

It's not the most optimized code, but i'm slowly learning it. ;)

---

### Post 176
**r/learnrust** · score=3 · comments=3 · upvote_ratio=1.00 · age=1302d · [permalink](https://reddit.com/r/learnrust/comments/ykg2yk/the_arc_clone_war/)

**The Arc clone war**

Hi all, when trying to setup my http server based on Hyper to accept TLS connection I eventually made a lot of clones to share a context between each request processing. I would like to know if I made the right implementation.

Here is the code:

```rust
mod handlers;
mod config;
mod transformers;

use std::net::SocketAddr;
use std::str::FromStr;
use hyper::{Body, Request, Response};
use hyper::service::service_fn;
use hyper::server::conn::{AddrIncoming, Http};
use hyper::{StatusCode};
use handlers::{ECHO_HEADER, echo};
use handlers::forward;
use crate::config::Args;
use clap::Parser;
use futures::StreamExt;
use crate::transformers::RequestTransform;
use std::sync::Arc;
use log::{debug, error, info};
use tokio_rustls::rustls::{Certificate, PrivateKey, ServerConfig};
use crate::handlers::HttpContext;

struct Settings {
    pub store_requests: bool
}

struct ServerState {
    pub settings: Settings
}

type Acceptor = tokio_rustls::TlsAcceptor;

fn tls_acceptor(cert_der: &[u8], key_der: &[u8]) -> Acceptor {
    let key = PrivateKey(cert_der.into());
    let cert = Certificate(key_der.into());
    Arc::new(
        ServerConfig::builder()
            .with_safe_defaults()
            .with_no_client_auth()
            .with_single_cert(vec![cert], key)
            .unwrap(),
    )
        .into()
}

async fn route(req: Request<Body>, state: Arc<ServerState>) -> Result<Response<Body>, hyper::Error> {
}

#[tokio::main]
async fn main() {
    env_logger::init();
    debug!("starting up...");
    let args = Args::parse();
    let server_addr = format!("{}:{}", args.host, args.port);
    let addr = SocketAddr::from_str(&server_addr).unwrap_or_else(|_| panic!("{}: invalid host", &server_addr));

    const CERT: &[u8] = include_bytes!("../certificates/server-crt.der");
    const PKEY: &[u8] = include_bytes!("../certificates/server-rsa.der");

    let listener = tls_listener::builder(tls_acceptor(PKEY, CERT))
        .max_handshakes(10)
        .listen(AddrIncoming::bind(&addr).unwrap());

    let http = Http::new();
    let state = Arc::new(ServerState { settings : Settings { store_requests : args.record_requests } });
    
    listener
        .for_each(|r| async {
            match r {
                Ok(conn) => {
                    let http = http.clone();
                    let c_state = state.clone();
                    tokio::spawn(async move {
                        let svc = service_fn(|req| route(req, c_state.clone()));
                        if let Err(err) = http.serve_connection(conn, svc).await {
                            error!("Application error: {}", err);
                        }
                    });
                }
                Err(err) => {
                    error!("Error accepting connection: {:#?}", err);
                }
            }
        })
        .await;
}
```

I have to clone the state twice each time the server accept a new connection. I wonder if there is a better way?

Thank you by advance for your help.

---

### Post 177
**r/learnrust** · score=3 · comments=9 · upvote_ratio=0.80 · age=1667d · [permalink](https://reddit.com/r/learnrust/comments/ql09i6/whats_the_convention_for_importing_symbols/)

**What's the convention for importing symbols?**

What's the preferred way to import symbol names?  Specify each symbol and renaming as necessary to avoid collisions or just import the base modules?

Take the following code as an example of the first approach:

    use tokio;
    use warp;
    use warp::Filter;
    
    #[tokio::main]
    async fn main() {
        let root = warp::path::end().map(|| format!("Hello, World!"));
        warp::serve(root).run(([127, 0, 0, 1], 8080)).await;
    }

And the following code as an example of the second approach:

    use tokio::main as launch;
    use warp::{path, serve, Filter};
    
    #[launch]
    async fn main() {
        let root = path::end().map(|| format!("Hello, World!"));
        serve(root).run(([127, 0, 0, 1], 8080)).await;
    }

I've been following the second convention ever since I began learning Rust 6 months ago, however I think it makes code harder to read, but on the other hand the first convention seems to be inconsistent because, as I understand it, the compiler forces me to import traits directly.  I actually prefer the first convention, but I also have a thing for consistency.

---

### Post 178
**r/learnrust** · score=3 · comments=5 · upvote_ratio=1.00 · age=1447d · [permalink](https://reddit.com/r/learnrust/comments/v9g1yr/simple_timer/)

**Simple timer**

Hi, super noob here, please can you help me understand why this does not work?

I just want to create a timer that restarts randomly, using tokio because I want to learn async.

    use rand::{thread_rng, Rng};
    use std::time::Duration;
    use tokio;
    use tokio::io::Result;
    //mod timer;
    
    fn get_random_num_between(start: u64, end: u64) -> u64 {
        let mut rng = thread_rng();
        return rng.gen_range(start..end);
    }
    
    async fn callback1() {
        println!("I'm learning...")
    }
    
    async fn timer() {
        let five_seconds = Duration::new(5, 0);
    
        let mut interval = tokio::time::interval(five_seconds);
        loop {
            interval.tick().await;
    
            let ran_num = get_random_num_between(5, 20);
            let new_countdown_number = Duration::new(ran_num, 0);
    
            let new_timer = tokio::time::interval(new_countdown_number);
            interval = new_timer;
    
            callback1().await;
        }
    }
    #[tokio::main]
    async fn main() -> Result<()> {
        timer().await; // *await for testing purposes because I don't want to block the main thread.
        Ok(())
    }

---

### Post 179
**r/learnrust** · score=3 · comments=9 · upvote_ratio=1.00 · age=1893d · [permalink](https://reddit.com/r/learnrust/comments/ma8fyd/how_to_make_app_finish_on_panic_with_tokio_and/)

**How to make app finish on panic with tokio and warp?**

Suppose I have such code:

    async fn panic_everytime(){
        let hi = warp::path("hello")
            .map(|| {
                panic!("Hello");
                ""
            });
        warp::serve(hi).run(([127, 0, 0, 1], 80)).await;
    }
    
    fn main() {
        let runtime = runtime::Builder::new_multi_thread()
            .thread_name("main-site-worker")
            .enable_io()
            .build()
            .expect("Failed to create runtime");
        runtime.block_on(panic_everytime());
    }

I want to my app to finish with error but it just prints that and continue to work:

        Finished dev [unoptimized + debuginfo] target(s) in 3.56s
         Running `target\debug\test_warp.exe`
    thread 'main-site-worker' panicked at 'Hello', src\main.rs:38:13
    note: run with `RUST_BACKTRACE=1` environment variable to display a backtrace
    thread 'main-site-worker' panicked at 'Hello', src\main.rs:38:13
    thread 'main-site-worker' panicked at 'Hello', src\main.rs:38:13
    thread 'main-site-worker' panicked at 'Hello', src\main.rs:38:13
    thread 'main-site-worker' panicked at 'Hello', src\main.rs:38:13
    thread 'main-site-worker' panicked at 'Hello', src\main.rs:38:13
    thread 'main-site-worker' panicked at 'Hello', src\main.rs:38:13
    thread 'main-site-worker' panicked at 'Hello', src\main.rs:38:13
    thread 'main-site-worker' panicked at 'Hello', src\main.rs:38:13
    thread 'main-site-worker' panicked at 'Hello', src\main.rs:38:13

How can I make my application to shutdown on panic in request handler?

---

### Post 180
**r/rust** · score=2 · comments=19 · upvote_ratio=0.56 · age=312d · [permalink](https://reddit.com/r/rust/comments/1m3wk32/how_to_fire_off_an_asynchronous_notification_in/)

**How to Fire Off an Asynchronous Notification in Rust Without Blocking the Main Flow, Similar to Go's Goroutines? What's the idiomatic way in Rust to run a fire-and-forget async task like this without blocking the main flow?**

I'm coming from Go, where I can easily spawn a lightweight goroutine to handle a non-critical task like sending a notification. For example, in a web server handling thousands of requests, I might have code like this in the middle of a handler:  
*// Main flow continues normally*

    go func() {err := notifyUser(userID, message)if err != nil {log.Error("Notification failed: ", err)}}()

This doesn't block the main request handler, it runs asynchronously, logs any errors if it fails, and doesn't affect the primary flow regardless of success or failure. Goroutines are efficient for this because they're green threads managed by the runtime, so spawning one per request isn't a big deal even at high scale.

Now, I'm trying to achieve something similar in Rust for a web server (e.g., using Axum) where this notification might be triggered in thousands of requests per minute. I don't want to spawn a full OS thread each time via std::thread::spawn, as that could be resource-intensive and lead to performance issues.

Questions:

* What's the idiomatic way in Rust to run a fire-and-forget async task like this without blocking the main flow?
* Does Rust have a concept similar to green threads or lightweight coroutines for this? I've heard about async/await with runtimes like Tokio, but I'm not sure it's always the best.
* Ideally, the solution should just log errors (using something like the log crate) and let the main flow proceed uninterrupted.

Any code examples or crate recommendations would be awesome! Thanks!

---

### Post 181
**r/rust** · score=2 · comments=5 · upvote_ratio=0.75 · age=468d · [permalink](https://reddit.com/r/rust/comments/1ioti4j/rust_newbie_struggling_with_async_write_of/)

**Rust newbie struggling with async write of multipart (axum/multer)**

I am trying to stream chunks of my multipart upload to disk. (Previously I used `field.bytes()` which works fine but can produce OOM on my raspberry pi). 

my code using multer v3.1.0 (through axum) looks like:
```
pub async fn write_all_chunks_of_field(path: &Path, mut field: Field<'_>) -> Result<(), Error> {
    info!(
        "Trying to write to {} - (content_type = {:?})",
        path.display(),
        field.content_type()
    );
    let mut file = File::create(path).await?;
    let mut c = 0;
    loop {
        match field.chunk().await {
            Err(e) => {
                error!("Error while chunking: {:?}", e);
                return Err(map_to_io_error(e));
            }
            Ok(option) => match option {
                None => {
                    info!("File written to {}", path.display());
                    break;
                }
                Some(b) => {
                    info!("{}: size = {}", c, b.len());
                    c += 1;
                    file.write_all(&*b).await?;
                }
            },
        }
    }
    Ok(())
}
```

Logs produced look like:
```
2025-02-13T19:22:45.628219Z TRACE axum::serve: connection 127.0.0.1:55554 accepted
2025-02-13T19:22:45.629305Z  INFO server::handler: Trying to write to "./data/upload_in_progress\\./67fd780
f-1c6f-421d-be72-d96ec240cdc5_BLKK7336.mp4" - (content_type = Some("video/mp4"))
2025-02-13T19:22:45.630431Z  INFO server::handler: 0: size = 31919
2025-02-13T19:22:45.630891Z  INFO server::handler: 1: size = 32768
2025-02-13T19:22:45.631552Z  INFO server::handler: 2: size = 65536
2025-02-13T19:22:45.632944Z  INFO server::handler: 3: size = 131072
2025-02-13T19:22:45.635134Z  INFO server::handler: 4: size = 262144
2025-02-13T19:22:45.638365Z  INFO server::handler: 5: size = 507904
2025-02-13T19:22:45.641431Z  INFO server::handler: 6: size = 507904
2025-02-13T19:22:45.644492Z  INFO server::handler: 7: size = 507904
2025-02-13T19:22:45.645066Z ERROR server::handler: Error while chunking: Error parsing `multipart/form-data
` request
```

I have tried curl, postman and my own tokio client app. It seems to happen always after 6-7 chunks, regardless of file being uploaded and content_type. 
Anything that's smaller than that seems to run through without issues.

I am new to async programming in rust, so I am sorry if I made some obvious mistake. Any help welcome that would aid me in finding my issue would be highly appreciated 


PS:
I posted this also in https://github.com/rwf2/multer/issues/67


---

### Post 182
**r/rust** · score=2 · comments=0 · upvote_ratio=0.67 · age=434d · [permalink](https://reddit.com/r/rust/comments/1jfdavr/i_rewrote_sublist3r_in_rust_to_learn_asyncawait/)

**I rewrote Sublist3r in Rust to learn async/await and Tokio**

(no body — link/image post)

---

### Post 183
**r/learnrust** · score=2 · comments=46 · upvote_ratio=0.75 · age=948d · [permalink](https://reddit.com/r/learnrust/comments/17duurw/resources_for_learning_async_rust/)

**Resources for Learning Async Rust**

I have taken a look into Rust's Asynchronous Book as well as Tokio Getting Started Documentation and still couldn't understand a thing. The Tokio doc was making sense at the start but I completely lost the track as I was moving forward. 

It's not my first time being introduced to Async. I have used Async in Javascript and have understood it, but donno why I struggle with Rust's Async. Can anyone please recommend me anything to get started with Async Rust?. Also, to use crates like Actix, Ax, I think I need to use these Async functionalities, so I got no choice ig

---

### Post 184
**r/learnrust** · score=2 · comments=2 · upvote_ratio=1.00 · age=1020d · [permalink](https://reddit.com/r/learnrust/comments/15o6ule/how_to_call_an_async_function_inside_a_closure/)

**How to call an async function inside a closure inside a tokio test?**

Hello guys, I'm stuck on something and I hope you guys can help me.
For those who know it, I'm following the  `Rust: from zero to production` book but I went a bit on my own way because I have an SMTP email client instead of using an online REST API service to send emails.

I have a tokio test annotated with the `#[tokio::test]` macro and I have an `EmailClient` trait that I'm mocking using the `mockall` crate (I'm using `#[automock]`)

My `EmailClient` has a function `send_email` and I want to check that this function has been called with a confirmation URL inside the `text_content` parameter.

Here is the relevant piece of my code that I'm stuck on:

```rust
let mut email_client_mock = MockEmailClient::new();
email_client_mock
    .expect_send_email()
    .withf(
        move |recipient: &Contact, subject: &str, text_content: &str| {
            assert_eq!(recipient, &contact);
            assert_eq!(subject, String::from("Welcome !"));
            let confirmation_link = get_single_link(text_content);
            let confirmation_link = Url::parse(confirmation_link.as_str()).unwrap();
            let response = reqwest::get(confirmation_link).await.unwrap();
            assert_eq!(response.status().as_u16(), 200);
            true
        },
    )
    .times(1)
    .returning(|_, _, _| Ok(()));
```

At first I wanted to move the variable `confirmation_link` out of my closure so I can use it outside of my mock's configuration but apparently that's not possible.
That's why I ended up writing my whole test inside the `withf` function.

Now the issue is that I can't use `await` because this is NOT an asynchronous closure. But when I write my closure as `async move`, I then get an error telling me async closures is an unstable feature and giving me [this link](https://github.com/rust-lang/rust/issues/62290)

So then I tried to use the runtime created by `#[tokio::test]` and block on the call instead of using `await`

```rust
let response = Handle::current()
                .block_on(reqwest::get(confirmation_link))
                .unwrap();
```

But that doesn't work as expected, it compiles fine but I get a runtime error

>thread 'actix-server worker 0' panicked at 'Cannot start a runtime from within a runtime. This happens because a function (like `block_on`) attempted to block the current thread while the thread is being used to drive asynchronous tasks.', tests/api/subscriptions_confirm.rs:46:22

I don't understand anymore how to handle this situation now.
Is there really no way I can get `confirmation_link` out of my closure?
If that's so, then how can I send an HTTP request using `reqwest` inside my closure since this is an asynchronous call?

Thanks for your answers

---

### Post 185
**r/learnrust** · score=2 · comments=5 · upvote_ratio=0.67 · age=1516d · [permalink](https://reddit.com/r/learnrust/comments/tuu3rc/how_to_read_and_write_files_with_options_async/)

**How to read and write files with options async (non-blocking) in Rust?**

The _sync_ version of reading/writing files is as per the [rust docs](https://doc.rust-lang.org/std/fs/struct.OpenOptions.html):

    use std::fs::OpenOptions;

    let file = OpenOptions::new()
                .read(true)
                .write(true)
                .create(true)
                .open("foo.txt");

How do you do this same thing [_async_ using tokio](https://docs.rs/tokio/latest/tokio/io/trait.AsyncWriteExt.html)? I only see basic examples like this:

    use tokio::io::{self, AsyncWriteExt};
    use tokio::fs::File;

    #[tokio::main]
    async fn main() -> io::Result<()> {
        let data = b"some bytes";

        let mut pos = 0;
        let mut buffer = File::create("foo.txt").await?;

        while pos < data.len() {
            let bytes_written = buffer.write(&data[pos..]).await?;
            pos += bytes_written;
        }

        Ok(())
    }

I am new to rust and am looking for how to achieve the equivalent of the [Node.js API](https://nodejs.org/docs/latest-v9.x/api/fs.html#fs_fs_open_path_flags_mode_callback), where you specify the file's mode and flags for read/write/create/append/etc.. Not sure the Rust way of doing this async.

---

### Post 186
**r/learnrust** · score=2 · comments=1 · upvote_ratio=0.75 · age=55d · [permalink](https://reddit.com/r/learnrust/comments/1safa6f/tokioaxum_stacktrace/)

**Tokio/Axum Stacktrace**

I’ve set RUST\_BACKTRACE=1, but the stacks before calling async functions are still missing. Is there anything I can do? I want to log those details in apps running on remote servers. Without full stacktrace it would be hard to debug..

---

### Post 187
**r/learnrust** · score=2 · comments=2 · upvote_ratio=1.00 · age=174d · [permalink](https://reddit.com/r/learnrust/comments/1pdv7kc/cant_figure_out_how_to_use_futuressinkextclose/)

**Can't figure out how to use `futures::SinkExt::Close`**

Hey everyone,

I am working in this TCP client that is working fine. There are probably tons of mistakes and improvements, pls ignore them, since I am still figuring out a lot of rust at this  point.

    use futures::{SinkExt, StreamExt};
    use tokio::io::{AsyncReadExt, AsyncWriteExt};
    use tokio::net::tcp::{OwnedReadHalf, OwnedWriteHalf};
    use tokio::net::{TcpListener, TcpStream};
    use tokio::time::{Duration, timeout};
    use tokio_util::codec::{FramedRead, FramedWrite, LengthDelimitedCodec, LinesCodec};
    
    // MORE CODE UP HERE ...
    async fn send(addr: String, msg: &str) -> std::io::Result<()> {
        // NOTE: Usually we dont want to panic, but if we can't bind to tcp port there is nothing we can
        // do.
        let stream = TcpStream::connect(&addr)
            .await
            .expect("failed to bind port");
    
        let (read_half, write_half) = stream.into_split();
    
        let read_framed = FramedRead::new(read_half, LinesCodec::new());
    
        let mut write_framed: FramedWrite<tokio::net::tcp::OwnedWriteHalf, LinesCodec> =
            FramedWrite::new(write_half, LinesCodec::new());
    
        // We want to send a msg and wait for a response with timeout before finishing
        write_framed = client_outbound(write_framed, msg).await;
        // FIX: Why I can't use this?
        // write_framed.flush().await;
    
        client_inbound(read_framed).await;
    
        // FIX: Why I can't use this?
        // write_framed.close().await;
        <FramedWrite<tokio::net::tcp::OwnedWriteHalf, LinesCodec> as SinkExt<String>>::close(
            &mut write_framed,
        )
        .await
        .expect("break");
    
        Ok(())
    }
    // MORE CODE DOWN HERE...

but I am really confused on why I can't use the:

`write_framed.close().await;`

The error I get is quite confusing or mostly likely I am just not at the level to comprehend yet:

    error[E0283]: type annotations needed
       --> achilles-cli/src/socket/tcp.rs:52:18
        |
     52 |     write_framed.close().await;
        |                  ^^^^^
        |
        = note: multiple `impl`s satisfying `_: AsRef<str>` found in the following crates: `alloc`, `core`:
                - impl AsRef<str> for String;
                - impl AsRef<str> for str;
        = note: required for `LinesCodec` to implement `Encoder<_>`
        = note: required for `FramedWrite<tokio::net::tcp::OwnedWriteHalf, LinesCodec>` to implement `futures::Sink<_>`
    note: required by a bound in `futures::SinkExt::close`
       --> .cargo/registry/src/index.crates.io-1949cf8c6b5b557f/futures-util-0.3.31/src/sink/mod.rs:65:26
        |
     65 | pub trait SinkExt<Item>: Sink<Item> {
        |                          ^^^^^^^^^^ required by this bound in `SinkExt::close`
    ...
    183 |     fn close(&mut self) -> Close<'_, Self, Item>
        |        ----- required by a bound in this associated function
    help: try using a fully qualified path to specify the expected types
        |
     52 -     write_framed.close().await;
     52 +     <FramedWrite<tokio::net::tcp::OwnedWriteHalf, LinesCodec> as SinkExt<Item>>::close(&mut write_framed).await;

the compiler tells me to use:

    <FramedWrite<tokio::net::tcp::OwnedWriteHalf, LinesCodec> as SinkExt<String>>::close(
            &mut write_framed,
        )
        .await
        .expect("break");

and that works fine. But I would like to understand why I can't use the short form. What am I missing here?

I took a look at rust docs but wasn't really helpful tbh and I also couldn't find some examples using it. AI only spills nonsense about this, so I am quite a little stuck. Would appreciate any help

---

### Post 188
**r/learnrust** · score=2 · comments=0 · upvote_ratio=0.67 · age=324d · [permalink](https://reddit.com/r/learnrust/comments/1lu3dq6/need_explanation_of_async_fnmut_static_arc/)

**Need explanation of `async`, `FnMut` + `'static` + `Arc` + calling over `&self`**

Hi!

I've been doing some pet project also using it in a way to polish some fundamentals. And I think I need some clarifications regarding all the combination that is stated in the title.

My attempts, the thoughts and all comments are written below. It's gonna be much appreciated if you will correct me in all the cases I am wrong. I have pretty much of SDE experience but sometimes Rust makes me think I do not.

**TLDR**: [Rust Playground link](https://play.rust-lang.org/?version=stable&mode=debug&edition=2024&gist=a601efc7482b38d1196eb4a3eddbf3d7) (includes all the comments)

Consider the following library func

    fn library_fn<F, T>(mut f: F) -> ()
    where
        F: 'static + FnMut() -> T + Send,
        T: 'static + Future<Output = ()> + Send,
    { 
        /* Some library code */
    
    }

and the following application's struct and funcs

    struct T {}
    
    impl T {
        async fn foo(&self) {
            println!("foo")
        }
        
        #[tokio::main]
        async fn outer(self) {
            library_fn(
                /* how to call self.foo() here in closure? */
            );
        }
    }

The question is stated above, but once again.

>How to call `self.foo()` there, in closure? And why exactly that way?

Variant 1.

            library_fn(async || {
                _self.foo().await
            });
    
    "`_self` does not live long enough"

IIUC, the `async` closure might (and probably will) be called AFTER the `library_fn` call is over, thus `_self` is dropped to that moment. Ok.

Variant 2.

            library_fn(async move || {
                // _self.foo().await; // Neither this nor next works
                _self.clone().foo().await
            });
    
    "async closure does not implement FnMut because it captures state from its environment (rustc)"

I am not sure I get it. `FnMut` is supposed to represent the closure that might be called many times. And if `Arc` is "ref counter that owns the data" why it just cannot be used/copied while holding the ref to the data that is moved to heap (I hope?) when `Arc` is created? What's the matter?

Variant 3.

            library_fn(move || {
                let _self = _self.clone();
                
                async {
                    
                }
            });

Without `move` on top closure

    "closure may outlive the current function, but it borrows `_self`, which is owned by the current function"

With `move`: OK

Variant 3.1.

            library_fn(move || {
                let _self = _self.clone();
                
                async {
                    _self.foo().await
                }
            });
    
    async block may outlive the current function, but it borrows `_self`, which is owned by the current function,
    Hint: to force the async block to take ownership of `_self` (and any other referenced variables), use the `move` keyword

The closures are lazy. So, before it's called inside `library_fn`, where is that `_self`? It's associated with the closure context and will not be GCed earlier?

And it doesn't even have the hint like "function requires argument type to outlive `'static` I assume because `_self` now belongs to the closure. So, since the closure owns it there's no borrowing, thus no `'static` requirement.

Although IDK then what `'static` for `FnMut` and for returned `Future` mean. Does it prevent to pass closure by reference? Capturing the non-`'static` references?

But I do need to call `foo`, that is async, so I need async context, so async block (???) it's just a future constructor with the block/scope becoming the body of it, right? Not the inner closure?

And this thing also required to be `'static`. I am not sure by the way how it could be non-static, but if it's kinda of "runtime-function", aka functor and whatever, then how exactly this is `'static` Because it's defined? But every `Future` is defined somewhere? Anyway...

And why would the library have these \`'static\` trait constraints at all? What would happen if they were not?

Variant 4.

            library_fn(move || {
                let _self = _self.clone();
                
                async move {
                    _self.foo().await
                }
            });

This finally works. Why? How?

What's happened with `'static` requirement? Is it gone because it covers only references and here we are owning the values of smart pointers? And it does not relate to the `Future` object itself?

Am I correct, that here:

* \_self: Transfer ownership to the closure
* \_self: Transfer ownership to the Future's body?

Why then it wasn't working with Variant 2? If the ownership could be transferred in 2 steps to the Future's body, (thru the closure) why it cannot be transferred in 1 step?

What's the point then of just `async move`?



Thanks for reading all of this! Any clarifications even the smaller or fragmented gonna be much appreciated! If it matters, then:

    $ rustc --version
    rustc 1.88.0 (6b00bc388 2025-06-23)

---

### Post 189
**r/learnrust** · score=2 · comments=11 · upvote_ratio=1.00 · age=683d · [permalink](https://reddit.com/r/learnrust/comments/1e2mrvt/changing_a_generic_type/)

**Changing a Generic Type**

Hey. I tried to make a post a little while ago, but I didn't really prepare any examples to go with my question (my bad).

I'm working on creating a web server wrapper around Hyper, and I've got a problem.

First off - the ideal result would be something like this:

    #[tokio::main]
    async fn main() {
        Server::bind("0.0.0.0:8081", handler)
            .with_state(AppState { router }) // Router comes from somewhere else.
            .listen()
            .await?;
    }
    
    async fn handler(req: Request, state: &AppState) -> String {
    	// Do something before every request.
    	state.router.handle(&req)
    	// Do something after every request.
    }

I've taken a lot of inspiration from Axum, but want to make a "less magical" version, where the Router is not at the root of the server.

Now, I have to make sure to accept an async function with a given signature as an argument in the bind method, and be able to take an optional state of type S. To do this I use bounds to describe what the generic type H and S is, and so on.

This is my approach:

    pub struct Server<H, HF, S>
    where
        H: Fn(Request, S) -> HF + Send + Sync + 'static,
        HF: Future<Output = String> + Send + Sync + 'static,
        S: Clone + Send + Sync + 'static
    {
        address: &'static str,
        handler: H,
        state: S
    }
    
    impl<H, HF, S> Server<H, HF, S>
    where
        H: Fn(Request, S) -> HF + Send + Sync + 'static,
        HF: Future<Output = String> + Send + Sync + 'static,
        S: Clone + Send + Sync + 'static
    {
        pub fn bind(address: &'static str, handler: H) -> Self {
            Server {
                address,
                handler,
                state: ()
            }
        }
    
        pub fn with_state<S>(self, state: S) -> Server<H, HF, S>
        where
            H: Fn(Request, S) -> HF + Send + Sync + 'static,
            S: Clone + Send + Sync + 'static
        {
            Server {
                address: self.address,
                handler: self.handler,
                state
            }
        }
    }
    
    impl<H, HF, S> Server<H, HF, S>
    where
        H: Fn(Request, S) -> HF + Send + Sync + 'static,
        HF: Future<Output = String> + Send + Sync + 'static,
        S: Clone + Send + Sync + 'static
    {
        pub async fn listen(self) {
            // Serve with hyper.
        }
    }

This will not compile. S is not (), and that kind of sucks for me. How do I handle these cases where I want S to initially be something, but by calling a method - it will change the signature of H to use the new S.

Any feedback on other parts of the example code is welcomed, as I really want to improve my Rust skills.

Thank you in advance!

---

### Post 190
**r/learnrust** · score=2 · comments=5 · upvote_ratio=1.00 · age=626d · [permalink](https://reddit.com/r/learnrust/comments/1fbtigi/writing_to_file_async_then_reading_again/)

**Writing to file (async), then reading again**

I am using `tokio::fs::File` to overwrite an existing file. If I immediately try to read it back out, it will sometimes return the old content, sometimes the new.

    #[tokio::main]
    async fn main() -> io::Result<()> {
        save_file(&[]).await?;
        save_file(&[1, 2, 3]).await?;
    
        let bytes_read = read_file()?;
        assert_eq!([1, 2, 3], *bytes_read);
    
        Ok(())
    }

It appears to ~~not fail anymore~~ fail less when I call `flush()` on the `File` after writing to disk. Which confuses me, because [the documentation on write\_all](https://docs.rs/tokio/latest/tokio/io/trait.AsyncWriteExt.html#method.write_all) says

>*This method will not return until the entire buffer has been successfully written* 

[Playground Link](https://play.rust-lang.org/?version=stable&mode=debug&edition=2021&gist=c422d8e7346a02e25e2758e45eab1ea4)

What am I missing? Many thanks in advance.

**Update:**

I found the following statement, hidden in Rusts documentation on [File::sync\_all](https://doc.rust-lang.org/std/fs/struct.File.html#method.sync_all) I found the following statement:

>Note, however, that `sync_all` is generally more expensive than closing a file by dropping it, because the latter is not required to block until the data has been written to the filesystem.

I guess that explains my problem.

---

### Post 191
**r/learnrust** · score=2 · comments=9 · upvote_ratio=1.00 · age=771d · [permalink](https://reddit.com/r/learnrust/comments/1c5brel/having_some_trouble_with_how_tokio_schedules/)

**Having some trouble with how Tokio schedules**

So I am trying to build a small application which receives messages from some websocket, processes each message and selects a subset based on some criteria. This subset is pushed into an mpsc channel. On the other end of the channel I have another process which takes these messages out and will perform some further processing. I use Tokio and Tokio-tungstenite.

So the basic setup is something like below. I have two tasks, the websocket (sender) and the receiver task. The receiver processing time is lower than the sender processing time, so I would expect the output to be like this:

## Expected output



`2024-04-16 09:19:05 - DEBUG: Receiver - next: 2504`

`2024-04-16 09:19:05 - DEBUG: Put message 2505 in queue.`

`2024-04-16 09:19:05 - DEBUG: Receiver - next: 2505`

`2024-04-16 09:19:05 - DEBUG: Put message 2506 in queue.`

`2024-04-16 09:19:05 - DEBUG: Receiver - next: 2506`

`2024-04-16 09:19:05 - DEBUG: Put message 2507 in queue.`

`2024-04-16 09:19:05 - DEBUG: Receiver - next: 2507`  


## Actual output

However, at times, the actual output is different and show various messages being put in queue and then various messages being taken out of the queue. E.g.:  


`2024-04-16 09:18:53 - DEBUG: Put message 2313 in queue.`

`2024-04-16 09:18:53 - DEBUG: Put message 2314 in queue.`

`2024-04-16 09:18:53 - DEBUG: Put message 2315 in queue.`

`2024-04-16 09:18:53 - DEBUG: Put message 2316 in queue.`

`2024-04-16 09:18:53 - DEBUG: Put message 2317 in queue.`

`2024-04-16 09:18:53 - DEBUG: Receiver - next: 2313`

`2024-04-16 09:18:53 - DEBUG: Receiver - next: 2314`

`2024-04-16 09:18:53 - DEBUG: Receiver - next: 2315`

`2024-04-16 09:18:53 - DEBUG: Receiver - next: 2316`

`2024-04-16 09:18:53 - DEBUG: Receiver - next: 2317`  


This is annoying and increases the overall latency. Am I missing something obvious here? I would expect the output to be nicely sequential as I use .await. Moreover, I tried to spawn multiple threads so the scheduler does not have to switch between them. Any help or insight would appreciated!



## Code

    use tokio_tungstenite::{WebSocketStream,
        connect_async
    };
    use log::{info, error, debug};
    use tokio::sync::mpsc;
    use anyhow::{bail, Result};
    use log4rs;
    
    
    pub struct SomeWebSocket {
        tx: mpsc::Sender<u64>,  // For sending data to other rust task
        nr_messages: u64, 
    }
    
    impl SomeWebSocket {
        pub fn new(message_sender: mpsc::Sender<u64>) -> SomeWebSocket{
            let nr_messages = 0;
            SomeWebSocket {tx: message_sender, nr_messages}
        }
        // We use running: &AtomicBool in the real version here
        async fn handle_msg(&mut self, msg: &str) -> Result<()> {
            // do some processing here which selects a subset of the messages
            self.tx.send(self.nr_messages);
            debug!("Send next message: {}", nr_messages);
            self.nr_messages += 1;
        }
    
        async fn run(&mut self) {
            // Connect to some websocket using connect_async
            let (ws_stream, _) = connect_async("wss.websockets").await?;
            let (mut socket_write, mut socket_read) = ws_stream.split();
            
            loop {
                let message = match socket_read.next().await {
                    Some(Ok(msg)) => msg,
                    Some(Err(err)) => {
                        error!("Error: {}", err);
                        continue;
                    }
                    None => {
                        info!("WebSocket connection closed.");
                        continue;
                    }
                };
                if let Err(e) =self.handle_msg(&message).await {
                    error!("Error on handling stream message: {}", e);
                    continue;
                }
            }
        }
    }
    
    async fn receiver(
        mut receiver1: mpsc::Receiver<u64>,
    ) {
        while let Some(msg) = receiver1.recv().await {
            debug!("REceived message in processor: {}",  );
            // Some other processing here
        }
    }
    
    #[tokio::main]
    async fn main() -> Result<(), Box<dyn Error>> {
        // Create a new Tokio runtime
        let rt = Builder::new_multi_thread()
            .worker_threads(2) // Set the number of worker threads
            .enable_all()
            .build()
            .unwrap();
    
        // Create channels for communication
        let (tx, rx1) = mpsc::channel::<u64>(1000);
    
        log4rs::init_file("logconfig.yml", Default::default()).expect("Log config file not found.");
        info!("We now have nice logging!");
        
        // Spawn receiver task on a separate thread
        let receiver_task = rt.spawn(async move {
            receiver(rx1).await;
        });
    
        // Spawn websocket task on a separate thread
        let websocket_task = rt.spawn(async move {
            let mut websocket = SomeWebSocket::new(tx);
            if let Err(e) = websocket.run().await {
                error!("Error running websocket: {}", e);
            }
        });
    
        // Await for all tasks to complete
        let _ = tokio::join!(
            receiver_task,
            websocket_task
        );
        Ok(())
    }
    
    
    

---

### Post 192
**r/learnrust** · score=2 · comments=4 · upvote_ratio=1.00 · age=693d · [permalink](https://reddit.com/r/learnrust/comments/1dunv75/lifetime_problem_while_working_on_async_closures/)

**Lifetime problem while working on async closures**

Hi, could someone explain me why third block in main doesn't work: [https://play.rust-lang.org/?version=stable&mode=debug&edition=2021&gist=c4dcf3439126dee8ff31e2321444b915](https://play.rust-lang.org/?version=stable&mode=debug&edition=2021&gist=c4dcf3439126dee8ff31e2321444b915)

Short explanation of problem:

I want to send (any) closure: `impl FnOnce(&'a T) -> impl Future<Output=()> + 'a` between threads.

To send it i'm boxing everything (for now) to same sized objects for all closures:

~~type BoxedAsyncFn<'a, T> = Box<dyn (FnOnce(&'a T) -> Pin<Box<dyn Future<Output = ()> + 'a>>) + Send + 'a>~~  
(look on update)

To send it i'm using `tokio::sync::mpsc` and receiving it like this:

    async move  {
        let state = 7;
        if let Some(async_fn) = receiver.recv().await {
            let closure = BoxedAsyncFn::from(async_fn);
            let future = closure(&state); //error[E0597]: `state` does not live long enough
            future.await;
        }
    }

While calling closure to get future i'm getting lifetime error even after marking future with 'a:FnOnce(& 'aT) -> Pin<Box<dyn Future<Output = ()> + 'a>> I thought that this notation enforces that returned future can live only as long as input reference to closure, but that's not the case. Could someone explain me where and why i'm wrong?

___

# Update

As u/Excession68 suggested i took out lifetime from type signature, moved to `'static` lifetime of closure and used `for<'a>` notation to inform compiler about lifetime propagation:

    type BoxedAsyncFn<T> = Box<dyn ( for<'a> FnOnce(&'a T) -> BoxFuture<'a, ()>) + Send + 'static>

This moved problem from invoking closure to creating it: [https://play.rust-lang.org/?version=stable&mode=debug&edition=2021&gist=70b4b68a3e595b2326087952ff94f0c5](https://play.rust-lang.org/?version=stable&mode=debug&edition=2021&gist=70b4b68a3e595b2326087952ff94f0c5)

---

### Post 193
**r/learnrust** · score=2 · comments=5 · upvote_ratio=1.00 · age=766d · [permalink](https://reddit.com/r/learnrust/comments/1ca06ku/question_about_data_structure_and_representation/)

**Question about data structure and representation of DB data**

(Bonus points if you can relate any advice specifically to SeaORM...)

TL;DR: I'm trying to model DB data in which there is a base record that will point to a child record which is one of three disparate types.

I'm working on a personal project to organize my fairly-extensive collection of books, magazines and photos for my hobby. I have a very basic implementation I've used for about 15 or so years, and I had been working on a total rewrite in JavaScript using Node and Express.js. I'd like to do a Rust version as well, as a learning experience. I'm using Axum (+Tokio) and SeaORM thus far, for working with a SQLite DB. I've used `sea-orm-cli` to generate entities from my schema and now I need to work on the meat of the application.

Here's my conundrum, and it stems from the vast difference between the static typing of Rust vs. the anything-goes of JS. The core entity of the DB is the `Reference`. It holds the data elements common to all three types (book, article, photos) and has a `has_one` relationship declaration for each of the three specific types (`Book`, `MagazineFeature` and `PhotoCollection`). The thing is, the generated code is written in such a way that it _appears_ to be requiring that a given `Reference` must have all three of the `has_one` elements, when in fact it should have exactly one of the three.

JavaScript (specifically using the Sequelize ORM) doesn't get caught up by this. When I do a query that pulls all the relations as well (which include `Author` and `Tag` relations, etc.) I simply get data for one and `null` for the other two. I can easily remove (or just ignore) the two object keys that are `null`.

With Rust, it appears that what I need to do is declare an `enum` of the three types, with the enum values typed with the corresponding entity structs. Where I'm struggling is whether this is the right approach and if so, how to tie it back to the SeaORM code. In the JavaScript/Sequelize code, I can do this:

    async function fetchSingleReferenceComplete(id) {
      const reference = await Reference.findByPk(id, {
        include: <object of specs for the relations>
      });

      return reference;
    }

I would love it if I could do something similar with Rust/SeaORM and have a singular data structure be returned.

**Edit**: For those interested, [this path](https://github.com/rjray/ismdb/tree/main/axum-server/src/entities) holds all the generated SeaORM entity code, and [this file](https://github.com/rjray/ismdb/blob/main/db/schema.sql) is the SQLite schema.

---

### Post 194
**r/learnrust** · score=2 · comments=3 · upvote_ratio=1.00 · age=797d · [permalink](https://reddit.com/r/learnrust/comments/1bk4blw/combine_tokio_stream_to_unique_events_channel/)

**Combine tokio stream to unique events channel**

I'm new with Rust and I'm encountering an issue with my Rust code where I'm trying to filter duplicate events received from multiple WebSocket providers as a stream of tokio.

Like I have 5 streams combine to 1 channel with duplicate events. How can I return a channel with unique events.

The main requirement is: You have multiple stream difference source of the same data, we want to make it available if one of them down, and get faster.

I think my current solution is just use HashSet to filter the combined channel but that kinda slow,  bottleneck etc.  
I hope someone got a best practice for this case. Thanks y'all.

    #[tokio::main]
    async fn main() -> anyhow::Result<()> {
        dotenv::dotenv().ok();
        setup_logger(None)?;
    
        let rpc_arr = vec![
            "wss://base-sepolia-rpc.publicnode.com".to_string(),
            "wss://base-sepolia.core.chainstack.com/ws/816ef78b90222acfbc6e82bab6a67e39".to_string(),
        ];
        let (event_sender, mut event_receiver): (Sender<Log>, _) = broadcast::channel(128);
    
        for rpc_url in rpc_arr {
            let ws_provider = Arc::new(get_ws_provider(&rpc_url).await?);
            let erc20_transfer_filter = Filter::new()
                .from_block(BlockNumber::Latest)
                .event("Approval(address,address,uint256)")
                .address(Address::from_str("").unwrap());
    
            let event_sender_clone = event_sender.clone(); // Clone the sender for use in each task
    
            tokio::spawn(async move {
                let mut stream = ws_provider
                    .subscribe_logs(&erc20_transfer_filter.clone())
                    .await
                    .unwrap()
                    .fuse();
    
                while let Some(event) = stream.next().await {
                    event_sender_clone.send(event).unwrap();
                }
            });
        }
    
        while let Ok(event) = event_receiver.recv().await {
            println!("channel received {:?}", event);
        }
    
        // TODO: I want channel that unique events Log
    
        Ok(())
    }

---

### Post 195
**r/learnrust** · score=2 · comments=6 · upvote_ratio=1.00 · age=916d · [permalink](https://reddit.com/r/learnrust/comments/181t75t/challenge_in_async_connection_with_mongodb/)

**Challenge in async connection with MongoDB**

Hi everyone,

I'm working on a Rust project where I'm trying to connect to MongoDB asynchronously, but I'm encountering an error that I can't seem to figure out. Here's the relevant part of my code:

```rust
use dotenv::dotenv;
use futures::TryStreamExt;
use mongodb::{bson::doc, Client, Collection};
use serde::{Deserialize, Serialize};

#[derive(Serialize, Deserialize, Debug)]
struct Restaurant {
    name: String,
    cuisine: String,
}

#[tokio::main]
async fn mongo_connection() -> mongodb::error::Result<()> {
    let mongo_db_uri = std::env::var("MONGODB_URI_LOCAL").expect("Couldn't find mongodb URI");
    let uri = mongo_db_uri.as_str();
    let client = Client::with_uri_str(uri).await?;
    let my_coll: Collection<Restaurant> = client.database("dbname").collection("collectionName");
    let result = my_coll.find_one(doc! {}, None).await?;
    println!("{:#?}", result);
    Ok(())
}

fn main() {
    dotenv().ok();
    let mongo_db_uri = std::env::var("MONGODB_URI_LOCAL").expect("Couldn't find mongodb URI");
    println!("Hello, world! {}", mongo_db_uri);
    let rt = tokio::runtime::Runtime::new().unwrap();
    rt.block_on(async {
        if let Err(e) = mongo_connection().await {
            eprintln!("Failed to connect to MongoDB: {}", e);
        }
    });
}
```

I'm getting the following error when I try to run this code:

Result<(), mongodb::error::Error> is not a future
the trait futures::Future is not implemented for Result<(), mongodb::error::Error>
Result<(), mongodb::error::Error> must be a future or must implement IntoFuture to be awaited
required for Result<(), mongodb::error::Error> to implement std::future::IntoFuture

The error occurs at the line if let Err(e) = mongo_connection().await.

I've been trying to troubleshoot this issue but haven't been able to figure out what's going wrong. Any insights or suggestions would be greatly appreciated!

Thanks in advance!

---

### Post 196
**r/learnrust** · score=2 · comments=3 · upvote_ratio=1.00 · age=831d · [permalink](https://reddit.com/r/learnrust/comments/1asd224/how_do_i_await_on_many_async_functions_that/)

**How do I await on many async functions that return Results?**

I have a webserver in axum and one of the helper functions is running queries on the dynamo database.

The helper function looks like this:
```rust
pub async fn process_query(builder: QueryFluentBuilder) -> Result<(Vec<T>, Option<HashMap<String, AttributeValue>>), JsonResponse>
```

The reason for the result is that then the handler could user the `?` operator to return the error and status code to the user and short circuit error handling in the handler and leave it to te helper function.

Now I want to process mulitple requests at once. I'd have multiple queries that i want to process in parallel.

```
let builders: Vec<QueryFluentBuilder> = Vec::new();

// make the builders

let fetches = builders.into_inter().map(process_query).collect();

let results: Vec<_> = tokio.try_join!(fetches).await?;
```

But I get this large message that fetches doesn't implement `IntoFuture`

```
Vec<impl std::future::Future<Output = Result<(Vec<_>, std::option::Option<HashMap<std::string::String, aws_sdk_dynamodb::types::AttributeValue>>), (http::StatusCode, axum::Json<serde_json::Value>)>>>` is not a futurethe trait `std::future::Future` is not implemented for `Vec<impl std::future::Future<Output = Result<(Vec<_>, std::option::Option<HashMap<std::string::String, aws_sdk_dynamodb::types::AttributeValue>>), (http::StatusCode, axum::Json<serde_json::Value>)>>>`Vec<impl std::future::Future<Output = Result<(Vec<_>, std::option::Option<HashMap<std::string::String, aws_sdk_dynamodb::types::AttributeValue>>), (http::StatusCode, axum::Json<serde_json::Value>)>>> must be a future or must implement `IntoFuture` to be awaitedrustcClick for full compiler diagnostic
```

---

### Post 197
**r/learnrust** · score=2 · comments=4 · upvote_ratio=1.00 · age=965d · [permalink](https://reddit.com/r/learnrust/comments/170o0dp/how_to_split_this_type_in_cleaner_sub_expressions/)

**How to split this type in cleaner sub expressions?**

Probably me doing a brain-fart, but I have this function:  

```rust
async fn handler() -> Result<StreamBody<impl Stream<Item = Result<Bytes,io::Error>>>, AppError> {
    let file = tokio::fs::File::open("/dev/uradom").await?;
    let stream = tokio\_util::io::ReaderStream::new(file);
    Ok(StreamBody::new(stream))
}
```

Which works great but I would like to split the return value into more readable sub-expressions/types. I've tried several syntax using type or where but nothing compiles...

---

### Post 198
**r/learnrust** · score=2 · comments=5 · upvote_ratio=1.00 · age=1047d · [permalink](https://reddit.com/r/learnrust/comments/1507is0/im_trying_and_failing_to_compile_someone_elses/)

**I'm trying and failing to compile someone else's project to wasm.**

I'm trying to compile [this scraper](https://github.com/metalwarrior665/actor-rust-scraper) to wasm, the goal being running it on docker wasi/wasm.

I'm on windows, running rust commands through powershell (not wsl)

So far I've tried this:

1. Installing wasm target: `rustup target add wasm32-wasi`

2. Using the [environment variables from here](https://github.com/tokio-rs/tokio/commit/6d3f92dddc510e9276191cfab1b0432ce8248589): 

* `CARGO_TARGET_WASM32_WASI_RUNNER: "wasmtime run --"`

* `RUSTFLAGS: --cfg tokio_unstable -Dwarnings`

3. Building the project with `cargo build --target wasm32-wasi --release`

The error I run in to is this: 

    error[E0425]: cannot find function `block_in_place` in module `tokio_task`
      --> C:\Users\me\.cargo\registry\src\index.crates.io-6f17d22bba15001f\async-scoped-0.6.1\src\spawner.rs:52:29
       |
    52 |                 tokio_task::block_in_place(|| {
       |                             ^^^^^^^^^^^^^^ not found in `tokio_task`
    
    For more information about this error, try `rustc --explain E0425`.
    error: could not compile `async-scoped` (lib) due to previous error



I've tried changing the dependency versions (resulted in different errors), I tried to write an alternative method that didn't rely on `tokio_task` (a module from `async-scoped`).

What should I do to debug this, or is the task of compiling a random project to wasm just too ambitious?

---

### Post 199
**r/learnrust** · score=2 · comments=4 · upvote_ratio=0.75 · age=1088d · [permalink](https://reddit.com/r/learnrust/comments/1403y0f/how_to_handle_nested_futures/)

**How to handle nested futures?**

Coming from JavaScript/NodeJs it's very common to return a `Promise` inside an async function. JavaScript is smart enough to understand that there is no use of nesting the returning `Promise` inside another `Promise` and thus, the result is just the returning `Promise` (not a nested one).

For example (ignore the logic here, that not how I would measure time in real project):

    async function calculations() {
        return 8;
    }
    
    async function measure(callback) {
        const startTime = Date.now();
        const result = await callback()
        const finishTime = Date.now();
        console.log(`Callback Duration: ${finishTime - startTime}`);
    
        return result;
    }
    
    async function carry_measure() {
        return measure(calculations); // Not doing await here
    }
    
    async function main() {
        const result = await carry_measure(); // Doing only 1 await here
        console.log(result == 8);
    }
    main();

But Rust doesn't do that implicitly with `Future`s. I was trying to replicate the above example in Rust, but there are number of problems here:

    use std::future::Future;
    
    #[tokio::main]
    async fn main() {
        // Works
        let result = carry_measure_2().await;
        assert_eq!(result, 8);
    
        // Doesn't work
        let result = carry_measure(); // Line 10
        // assert_eq!(result.await, 8);
    }
    
    async fn calculations() -> i32 {
        // Some calculation
        8
    }
    
    async fn measure<F: Future>(future: F) -> F::Output {
        let start_time = std::time::SystemTime::now();
        let result = future.await;
        let finish_time = std::time::SystemTime::now();
        println!("Future duration: {:?}", finish_time.duration_since(start_time).unwrap());
    
        result
    }
    
    fn carry_measure<F>() -> impl Future<Output = F::Output>
    where F: Future<Output = i32> {
        measure(calculations())
    }
    
    async fn carry_measure_2() -> i32 {
        measure(calculations()).await
    }

`carry_measure_2` does work as intended, but it needs to call `await` twice (once inside it and once in the main function). Calling the `await` twice means I'm letting the runtime two opportunities to context switch, which isn't ideal (more context switching in a short time means more time wasted).

`carry_measure` is the closest thing I was able to create in order to not waste another `await`. While this method does compile, I'm not able to actual call it. Line 10 gives me the following error:

    error[E0282]: type annotations needed
      --> src/bin/promise_example.rs:10:18
       |
    10 |     let result = carry_measure();
       |                  ^^^^^^^^^^^^^ cannot infer type of the type parameter `F` declared on the function `carry_measure`
       |
    help: consider specifying the generic argument
       |
    10 |     let result = carry_measure::<F>();
       |                               +++++

I do not know how to overcome this error.

So my question is:

1. Is it possible to fix `carry_measure`?
2. Is it idiomatic to even solve this problem like I did with `carry_measure` ? Or should I stay with `carry_measure_2` as my solution to this.

Note that even Java have a solution to not have nested `Future`s, by using `CompletableFuture::thenCompose`, that why I assume there is a better solution to this in Rust.

---

### Post 200
**r/learnrust** · score=2 · comments=2 · upvote_ratio=1.00 · age=1103d · [permalink](https://reddit.com/r/learnrust/comments/13mxx3b/reqwest_create_file_and_write_to_it/)

**Reqwest, create file and write to it.**

Hi. Just trying to make a simple get "reqwest" and write the json response to a file.

Here's my code:

```rust
    #[tokio::main]
        async fn main() -> Result<(), reqwest::Error> {
            let response = reqwest::get("https://pokeapi.co/api/v2/pokemon?limit=1").await?; // just for learning purposes
            let body = response.text().await?;
            println!("{}", body);  // seems to work til here
            let mut file = std::fs::File::create("response.json")?;
            file.write_all(body)?;
            Ok(())
        }
```

Here is the error:


```
no method named `write_all` found for struct `File` in the current scope
    --> src\main.rs:7:15
     |
7    |             file.write_all(body)?;
     |                  ^^^^^^^^^ method not found in `File`
     |
    ::: C:\Users\RAFAEL\.rustup\toolchains\stable-x86_64-pc-windows-msvc\lib/rustlib/src/rust\library\std\src\io\mod.rs:1540:8
     |
1540 |     fn write_all(&mut self, mut buf: &[u8]) -> Result<()> {
     |        --------- the method is available for `std::fs::File` here
     |
     = help: items from traits can only be used if the trait is in scope
help: the following trait is implemented but not in scope; perhaps add a `use` for it:
     |
1    |     use std::io::Write;
     |

error[E0277]: `?` couldn't convert the error to `reqwest::Error`
 --> src\main.rs:6:59
  |
6 |         let mut file = std::fs::File::create("response.json")?;
  |                                                              ^ the trait `From<std::io::Error>` is not implemented for `reqwest::Error`
  |
  = note: the question mark operation (`?`) implicitly performs a conversion on the error value using the `From` trait
  = help: the following other types implement trait `FromResidual<R>`:
            <Result<T, F> as FromResidual<Result<Infallible, E>>>
            <Result<T, F> as FromResidual<Yeet<E>>>
  = note: required for `Result<(), reqwest::Error>` to implement `FromResidual<Result<Infallible, std::io::Error>>`

Some errors have detailed explanations: E0277, E0599.
For more information about an error, try `rustc --explain E0277`.
error: could not compile `tabela` due to 2 previous errors
```

It says method write_all() is not found in File, but I've copied the example code from std::fs::File docs.


Then I think my other problem is with the error in the ```Result<(), reqwest::Error>``` because it says "the trait `From<std::io::Error>` is not implemented for `reqwest::Error`"

How can I handle that? Is it because my simple code can result in different types of errors and my main is just "expecting" a reqwest::Error?

Would really appreciate some help, guys!
Thank you.


-------------------
UPDATE:
```rust
#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let response = reqwest::get("https://pokeapi.co/api/v2/pokemon?limit=1").await?;
    let body = response.text().await?;
    println!("{}", body);
    std::fs::write("response.json", body.as_bytes())?;
    Ok(())
}
```
It works.

As I said before, I think one of the errors was because reqwest.get() and std::fs::write() could give differents types of errors and in my original code I was only "accepting" (?) the reqwest one: ```async fn main() -> Result<(), reqwest::Error> {}```

So I ended up with this Box. Can someone explain, please?
Really appreciate!

---

### Post 201
**r/learnrust** · score=2 · comments=2 · upvote_ratio=1.00 · age=1210d · [permalink](https://reddit.com/r/learnrust/comments/10s0o3q/passing_a_tokioiobufreader_using_generics_as_an/)

**Passing a tokio::io::BufReader using Generics as an asyn_trait's method parameter**

Hello someone know what I need to do. I'm trying to pass a tokio::io::BufReader<R> to a async\_trait method. And it says Note: the following trait bounds were not satisfied: tokio::io::BufReader<R>: tokio::io::AsyncRead

&#x200B;

The code is :

&#x200B;

```rust
    #[async_trait]
    impl<R> FileStore<R> for S3Store {
        async fn put_object(&self, mut buffer_reader: BufReader<R>, path: &str) -> Result<FileStoreResult, Box<dyn Error>> {
            // let mut reader = BufReader::new(file);
            let mut buffer = Vec::new();
    
            buffer_reader.read_to_end(&mut buffer).await?;
    
            let response_data = self.bucket.put_object(path, &buffer).await?;
    
            if response_data.status_code() != 200 {
               return Ok(Failed)
            }
    
    
            return Ok(Success);
        }
    
        fn get_object(&self) -> Result<(), Box<dyn Error>> {
            todo!()
        }
    }
```

&#x200B;

&#x200B;

The full error:

&#x200B;

    The method `read_to_end` exists for struct `tokio::io::BufReader<R>`, but its trait bounds were not satisfied [E0599] method cannot be called on `tokio::io::BufReader<R>` due to unsatisfied trait bounds Note: the following trait bounds were not satisfied: `tokio::io::BufReader<R>: tokio::io::AsyncRead` which is required by `tokio::io::BufReader<R>: tokio::io::AsyncReadExt`.

---

### Post 202
**r/rust_gamedev** · score=2 · comments=21 · upvote_ratio=0.52 · age=360d · [permalink](https://reddit.com/r/rust_gamedev/comments/1l0wst9/an_open_source_rust_game_server_for_massive_scale/)

**An Open Source Rust Game Server for Massive Scale!**

Hey fellow Rust gamedevs!

The Trebuchet Network is inviting collaborators to the **2power4** initiative – an ambitious open-source project to engineer a game server capable of handling **10,000+ concurrent entities** at a sustained 60 FPS!

At the heart of this is `massive_game_server` (https://github.com/TrebuchetNetwork/massive\_game\_server), a 2D shooter server built with Rust, Tokio, WebRTC, and FlatBuffers. It's designed for scalability with concepts like AOI and sharding, but we're looking for skilled Rustaceans to help us truly push its limits and explore what's possible.

**The Vision:** To create foundational open-source technology for next-generation human experiences, from massive historical recreations to complex scientific simulations with thousands of interactive participants.

**Current Performance Insights & Engineering Challenges:**

* Our initial tests with hundreds of bots show exciting potential but also clear bottlenecks in areas like AI processing and state synchronization under heavy load.
* We're aiming to optimize for high-core count CPUs (like a 96-core Threadripper PRO 7995WX) and high-bandwidth networking.

**Why This is a Great Opportunity for Rust Developers:**

* **Deep Rust Performance Work:** Dive into optimizing async Tokio tasks, leveraging Rust's powerful concurrency features, enhancing data structures for cache efficiency, and profiling for microsecond gains.
* **Real-World Networking at Scale:** Refine WebRTC data channel usage and FlatBuffer serialization strategies for massive throughput.
* **Advanced Systems Architecture:** Contribute to player sharding, world partitioning, spatial indexing, and innovative AOI systems – all in Rust.
* **Build a Landmark Open Source Project:** Make your mark on a project aiming to redefine massive multiplayer capabilities.

**How to Get Involved & Contribute:**

1. **Explore the Codebase:** Dive into `massive_game_server` on GitHub:https://github.com/TrebuchetNetwork/massive\_game\_server
2. **Check out the** [`README.md`](https://github.com/TrebuchetNetwork/massive_game_server/blob/main/README.md) **and** [`CONTRIBUTING.md`](https://github.com/TrebuchetNetwork/massive_game_server/blob/main/CONTRIBUTING.md) (once available) for project structure and contribution guidelines.
3. **Look for Issues:** We'll be tagging issues suitable for new contributors and areas needing expert attention.
4. **Propose Ideas:** Have thoughts on architecture, algorithms, or specific optimizations? Open an issue or start a discussion!

We're looking for Rust developers who are passionate about performance, distributed systems, and the future of interactive online experiences.

Join us in pushing Rust gamedev to an unprecedented scale!

Questions? Ideas? Let's discuss in the comments!

---

### Post 203
**r/rust** · score=1 · comments=10 · upvote_ratio=0.56 · age=658d · [permalink](https://reddit.com/r/rust/comments/1emnre8/rust_async_background_task_for_realtime_data_on/)

**Rust Async & Background Task for Real-Time data on Trading System**

Hello,

I am a Rust beginner but a programmer for 10 years (C, Java). I am trying to implement a simple trading system in Rust, for high frequency trading.

Basically, I need to be able to update order book entries whenever I receive an update in the websocket's connection.

However, I'm finding tokio async stuff quite daunting and confusing.

What is the best way to keep listening for websocket updates on real-time data, update order book entries when that data is received while also being able to execute a trading strategy that reads the continuously order book entry data?

I would really appreciate your help!

---

### Post 204
**r/learnrust** · score=1 · comments=4 · upvote_ratio=1.00 · age=437d · [permalink](https://reddit.com/r/learnrust/comments/1jcmmig/dealing_with_complex_derivative_types_in_structs/)

**Dealing with complex derivative types in structs**

I have a struct with a couple type parameters. Inside that struct, I have some fields that have very complex types that are based on the type parameters. Clippy complains "warning: very complex type used". I can't create a type definition outside of the struct because they depend on the struct's type parameters. Is there a way to create a type definition inside the struct? Or perhaps to pass a type parameter to the type definition? Or do I just waive the warning and leave a comment?

Here is my simplified example:

    use std::pin::Pin;
    
    pub struct MyStruct<MyInput: Send + Sync, MyOutput: Send + Sync> {
        my_fn: Box<dyn Fn(MyInput) -> Pin<Box<dyn Future<Output = MyOutput> + Send + Sync>> + Send + Sync>,
    }
    
    impl<MyInput: Send + Sync, MyOutput: Send + Sync> MyStruct<MyInput, MyOutput> {
        pub fn new<Fut: Future<Output = MyOutput> + Send + Sync + 'static, Fun: Fn(MyInput) -> Fut + Send + Sync + 'static>(my_fn: &'static Fun) -> Self {
            Self { my_fn: Box::new(|i| Box::pin(my_fn(i))) }
        }
        pub async fn call_my_fn(&self, i: MyInput) -> MyOutput {
            (self.my_fn)(i).await
        }
    }
    
    async fn the_fn(i: String) -> String {
        i.clone()
    }
    
    #[tokio::main]
    async fn main() {
        let my_struct = MyStruct::new(&the_fn);
        
        let res = my_struct.call_my_fn("Hello world!".to_string()).await;
        
        println!("{}", res);
    }

[https://play.rust-lang.org/?version=stable&mode=debug&edition=2024&gist=74d968d215a081c0c9f0fdafb747e0a1](https://play.rust-lang.org/?version=stable&mode=debug&edition=2024&gist=74d968d215a081c0c9f0fdafb747e0a1)

---

### Post 205
**r/learnrust** · score=1 · comments=0 · upvote_ratio=1.00 · age=420d · [permalink](https://reddit.com/r/learnrust/comments/1jpncm6/network_library_wrapped_for_native_and_web/)

**Network library wrapped for native and web context - is rust good fit?**

I have following problem: I want to write a client library that'll be embedded either in native environment (iOS - so ObjectiveC bindings, Andorid - JNI bindings, or Cpp bindings) or run in broswer/node environment (Javascript); there's also .NET target but that one will probably stay because func tests etc. 

The client library will be a client for custom protocol on top of websockets and longpoll (think socketio or signalR), othwerise not much else. So a lot of asynchronous network.

What are my options to ideally have one codebase with as little if deffing as possible. 

I thought about using rust and wasi/wasm. But if I understand correctly, there are two problems to that approach. 

1) wasi/wasm network API is essentially just fetch/broswer or JS network API. So definitely different and more restrictited than native network APIs.

2) as the problem space is highly asynchronous, one would want to use async/await and probably async runtime (if in rust). But wasi/wasm requires wasi/wasm bindings futures based runtime and in native we'd probably want to go with tokio or smth. And not sure those two can be if/deffeed.

I'm also concerned about startup speed (this gets initialized when the app starts and it should be fast) and the overhead of interop. 

Our current implementation is in Cpp + custom binding generation, and pre-async-await JS (yeah, it's fun :D). But it's a bit of a mess. 

---

### Post 206
**r/learnrust** · score=1 · comments=5 · upvote_ratio=1.00 · age=754d · [permalink](https://reddit.com/r/learnrust/comments/1cjlna3/borrow_check_fail_with_borrowing_from_an_rwlock/)

**Borrow check fail with borrowing from an RwLock, and giving it to an async closure**

I would like to have a function that accepts an async closure, gives it a value that references data from an RwLock, and then return the closure's result. It looks something like this (but also [available as a playground](https://play.rust-lang.org/?version=stable&mode=debug&edition=2021&gist=6fac4616bd0ebc0d93b453245fca0eea)):


    use futures::Future;
    use tokio::sync::RwLock;

    struct Thing {}

    struct Application {
        things: RwLock<Vec<Thing>>,
    }

    impl Application {
        pub async fn with_data<'a, O, F, Fut>(&'a self, fun: F) -> O
        where
            F: FnOnce(Vec<&'a Thing>) -> Fut,
            Fut: Future<Output = O>,
            O: 'static,
        {
            let things = self.things.read().await;
            let mut filtered = vec![];
            for t in things.iter() {
                if true { // imagine some filtering logic
                    filtered.push(t);
                }
            }
            fun(filtered).await
        }
    }

    #[tokio::main]
    async fn main() {
        let app = Application {
            things: RwLock::new(Default::default()),
        };

        let filtered = app.with_data(|things| async { 42 }).await;
    }

The above code is fails borrow check with:


    error[E0597]: `things` does not live long enough
    --> src/main.rs:19:18
    |
    11 |     pub async fn with_data<'a, O, F, Fut>(&'a self, fun: F) -> O
    |                            -- lifetime `'a` defined here
    ...
    17 |         let things = self.things.read().await;
    |             ------ binding `things` declared here
    18 |         let mut filtered = vec![];
    19 |         for t in things.iter() {
    |                  ^^^^^^ borrowed value does not live long enough
    ...
    24 |         fun(filtered).await
    |         ------------- argument requires that `things` is borrowed for `'a`
    25 |     }
    |     - `things` dropped here while still borrowed

I don't understand why `things` would be borrowed, after the `fun(filtered).await` line ends. There are no references to it anywhere else. What I thought that with this signature:


        pub async fn with_data<'a, O, F, Fut>(&'a self, fun: F) -> O
        where
            F: FnOnce(Vec<&'a Thing>) -> Fut,
            Fut: Future<Output = O>,
            O: 'static,

Is expressing the following:

* I want you to give me an async closure `fun`
* `fun` will receive one parameter, a vec that has elements referencing &self
* Whatever `fun` returns, I will return that to you
* The return value of `fun` cannot contain any references (the 'static bound)

What am I missing?

(Note: I know about RwLockReadGuard::map(), unfortunately that does not let me call async functions, which I need for my filtering logic))

---

### Post 207
**r/learnrust** · score=1 · comments=14 · upvote_ratio=1.00 · age=1838d · [permalink](https://reddit.com/r/learnrust/comments/nd0r6j/async_code_in_thread/)

**async code in thread**

i'm trying to do something like this, very simplified pseudoish example, dont mind typos etc. basically i have list of jobs that i want to be completed with multiple threads, running max n amount of threads all the time while there are enough jobs, spawning new thread when one of the existing ones completes. 

    fn main() {
       let jobs =  Vec<Job>;
       let running_jobs = Arc<Mutex<0>>;
       let max_theads = 10;
       loop  {
           if running_jobs < max_threads { // limit thread amount
                let running_jobs_shared = Arc::clone(&running_jobs);
                thread::spawn(move || async move {
                    *running_jobs_shared.lock().unwrap() += 1;
                    async_handle_job(jobs.iter().next()).await;
                    *running_jobs_shared.lock().unwrap() -= 1;
                });
            }
       }
    }

i made this work with tokio runtime, but i dont like its behaviour where it spawns the n(max_threads) amount of threads, completes them all, and then starts new set of threads. i'd like to have n(max_threads) amount of threads running all the time while there are jobs to complete. new thread should be started as soon as one of the previous ones completes.  

i also made this without async function, and it works fine, but then i miss important interactive features i gain running it async.  problems is making async code run inside the thread without tokio runtime (if its even possible), i couldn't find much info about his either from google or docs. or if theres way to change tokio runtime behaviour to match my need, that would be fine too.  

    thread::spawn(move || async move {  

i'm not sure about this line, compiler allows me to run it with `move || async move` or `|| async move` but either of these doesn't seem to run the code.

---

### Post 208
**r/learnrust** · score=1 · comments=0 · upvote_ratio=1.00 · age=1165d · [permalink](https://reddit.com/r/learnrust/comments/11w8de3/reqwest_library_get_function_not_working/)

**Reqwest library get function not working?**

EDIT: Solved. Apparently, Reqwest doesn't set a default user agent. Is there any place where the default headers are documented?

Hi y'all,

So I wanted to try building a new project using Rust, and the project involves using dev.to's API. 

When I use the Python request library, everything works fine. 

However, the Rust/reqwest version doesn't work.

&#x200B;

Here's the Python version:

&#x200B;

&#x200B;

```
import requests

r = requests.get("https://dev.to/api/articles") # r.status_code is 200

```

Here's the Rust version:
```

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let client = reqwest::Client::new();
    let response = client
        .get("https://dev.to/api/articles?top=7&per_page=10")
        .send()
        .await?; // response.status() is 403
}

```

How do I fix it?

---

### Post 209
**r/rust_gamedev** · score=1 · comments=1 · upvote_ratio=0.67 · age=40d · [permalink](https://reddit.com/r/rust_gamedev/comments/1sochv1/published_push_based_single_threaded_reactive/)

**Published push based single threaded reactive programming library**

Hello,

[https://crates.io/crates/rx-rs](https://crates.io/crates/rx-rs)

My motivation for creating this library, was to use it for developing UI inside Godot + Rust. From start I was looking at which FRP library I should use, but most of them were missing features I needed or most of them are ASync and it does not work well with Godot.

This is heavily inspired by my previous workplace at gamedev company in-house Rx library, since I worked with it for over 5 years, those patterns really attached to me and I do see that they bring many benefits and reduce coupling of the systems, which I prefer over immidiate mode for doing UI in a game engine.

This is my first time attempting to implement it inside rust (I'm no expert in rust). Maybe I'm doing something wrong or redundant and it can be done in a better way? Also hope that this might be useful to someone else!

Thank you!

---

### Post 210
**r/rust** · score=0 · comments=4 · upvote_ratio=0.44 · age=30d · [permalink](https://reddit.com/r/rust/comments/1sx8wcb/project_oxidemc_an_async_engine_core_in_rust_with/)

**[Project] Oxide-MC: An async engine core in Rust with CI and multiplatform support!!**

I’m 16 and I’ve been working on **Oxide-MC**, an async engine core for Minecraft launchers. My goal was to create something ultra-lightweight for 4GB RAM devices and Tauri integration for individual launchers, for making launchers easy.

I want to acknowledge the sub rules: while I used LLMs to help with the initial boilerplate and complex JSON structs (Mojang's manifests are huge!, quicktype.io is amazing), the logic, system orchestration, and debugging were done by me.

**Big news:** Since my last (removed) post, a contributor (**nicolube**) joined the project via Discord! He just submitted a massive PR adding:

* Native Linux support (tar.gz/flate2).
* GitHub Actions for CI/CD (linting, testing).
* Code cleanup with Clippy/Fmt.
* Optimization of `if's`

# Features:

* **Async:** Built with Tokio/Reqwest.
* **Modpack Injection:** One-click ZIP URL injection. (Love this )
* **Portable JDK:** Automatic detection and download of Java 17/21.
* **Low Footprint:** <40MB RAM usage.

I’m looking for technical feedback on the architecture as I plan to add NeoForge support next and more support to Tauri (percentages of downloads, etc...)

**Links:**

* 🖥️ **GitHub:** [https://github.com/S3fflexDev/oxide-mc](https://github.com/S3fflexDev/oxide-mc)
* 📦 **Crates.io:** [https://crates.io/crates/oxide-mc](https://crates.io/crates/oxide-mc)

---

### Post 211
**r/rust** · score=0 · comments=0 · upvote_ratio=0.50 · age=1d · [permalink](https://reddit.com/r/rust/comments/1to4fw2/built_a_multidevice_terminal_dashboard_for/)

**Built a multi-device terminal dashboard for Flutter in Rust with ratatui + tokio + the Dart VM Service**

The bits I think are interesting Rust-side:

* `ratatui` for the dashboard, but in inline mode. I use DECSTBM (`\x1b[<top>;<bottom>r`) to carve a fixed scroll region at the bottom of the terminal so the user's scrollback stays visible above it. No alternate screen swap. Was the fiddliest part to get right.
* `tokio` + `tokio-tungstenite` for multiplexing one WebSocket per device to the Dart VM Service. One keystroke triggers a parallel hot reload across iOS + Android + simulators concurrently.
* `mdns-sd` for discovering Wi-Fi-paired iOS devices via Bonjour.
* `arboard` for the clipboard (replaced an embarrassing `pbcopy` spawn that didn't work on Linux).
* A small trait so every external spawn is mockable — zero real child processes in unit tests:

​```rust
#[async_trait]
pub trait CommandRunner: Send + Sync {
    async fn run(&self, program: &str, args: &[&str]) -> anyhow::Result<CommandOutput>;
}

pub struct TokioRunner;
pub struct MockRunner { /* ... */ }
​```

7 crates total (`fl-tui`, `fl-vmservice`, `fl-ios`, `fl-adb`, `fl-flutter`, `fl-core`, `fl-cli`). The pattern generalizes to anything with a daemon protocol + a runtime introspection layer over WebSocket, the Flutter thing is incidental.

I know its sound like a niche project hopefully I'll find my audience that also love programming using flutter :)

---

### Post 212
**r/rust** · score=0 · comments=12 · upvote_ratio=0.35 · age=114d · [permalink](https://reddit.com/r/rust/comments/1qu6acm/async_rust_gotcha_evolving_tokioselect_code_has/)

**Async Rust gotcha: evolving tokio::select! code has sharp edges**

… or a story about Cancellation safety, `FutureExt::then()`, insufficient tests, and I/O actors.  

How a `tokio::select!` can turn a correct loop into **silent data loss** under backpressure:

* The exact moment select! can **drop** your in-flight work
* Why `stream.next().then(async move { … await … })` could be  a trap
* The testing mistake that makes this bug *invisible*
* A simple fix pattern: **single I/O actor + bounded mpsc + backpressure via reserve()**

Read the write-up: [https://biriukov.dev/posts/async-rust-gocha-tokio-cancelation-select-future-then/](https://biriukov.dev/posts/async-rust-gocha-tokio-cancelation-select-future-then/)

Would love to hear feedback, alternative patterns, or war stories from folks building async systems.

---

### Post 213
**r/rust** · score=0 · comments=13 · upvote_ratio=0.11 · age=139d · [permalink](https://reddit.com/r/rust/comments/1q7alms/spark_an_iot_deployment_ecosystem_written_in_rust/)

**Spark: An IoT deployment ecosystem written in Rust (Tokio + Axum + Custom Protocol)**

Hi Rustaceans! 🦀

I'm an 18 y/o student working on an ecosystem for cyberdecks and edge devices. I wanted a way to deploy code to my Raspberry Pi cluster without the overhead of Docker or the slowness of Ansible.

So I built **Spark**.

**It consists of:**

* **Sparkle (Daemon):** Runs on the device. Uses `Tokio` for async I/O. It has a built-in reverse proxy (Gateway) so you don't need Nginx for static sites.
* **Spark (CLI):** Discovers devices via UDP broadcast and ships code via a custom length-prefixed TCP protocol wrapped in TLS (`rustls`).

**Features:**

* Supports GitHub & Self-hosted Git sources.
* Configuration via `spark.toml`.
* Zero dependencies on the target machine.

It's my first serious Rust project involving complex networking. Would love some code review or feedback!

Repo: [https://github.com/Velooroo/Flare](https://github.com/Velooroo/Flare)

https://preview.redd.it/unsscahec4cg1.png?width=1582&format=png&auto=webp&s=8b4a0ed44fba523c8b488d5d4693e913d16e8e41

---

### Post 214
**r/rust** · score=0 · comments=7 · upvote_ratio=0.42 · age=366d · [permalink](https://reddit.com/r/rust/comments/1kvt2fd/reft_a_pythoninspired_wrapper_for_rust_async/)

**Ref<T>: A Python-Inspired Wrapper for Rust Async Concurrency**

Hey r/rust!

I’ve been working on an idea called `Ref<T>`, a wrapper around `Arc<tokio::sync::RwLock<T>>` that aims to make async concurrency in Rust feel more like Python’s effortless reference handling. As a fan of Rust’s safety guarantees who sometimes misses Python’s “everything is a reference” simplicity, I wanted to create an abstraction that makes shared state in async Rust more approachable, especially for Python or Node.js developers. I’d love to share `Ref<T>` and get your feedback!

# Why Ref<T>?

In Python, objects like lists or dictionaries are passed by reference implicitly, with no need to manage cloning or memory explicitly. Here’s a Python example:

    import asyncio
    
    async def main():
        counter = 0
    
        async def task():
            nonlocal counter
            counter += 1
            print(f"Counter: {counter}")
    
        await asyncio.gather(task(), task())
    
    asyncio.run(main())

This is clean but lacks Rust’s safety. In Rust, shared state in async code often requires `Arc<tokio::sync::RwLock<T>>`, explicit cloning, and verbose locking:

    use std::sync::Arc;
    use tokio::sync::RwLock;
    
    #[tokio::main]
    async fn main() -> Result<(), Box<dyn std::error::Error>> {
        let counter = Arc::new(RwLock::new(0));
        tokio::spawn(task(counter.clone())).await??;
        tokio::spawn(task(counter.clone())).await??;
        Ok(())
    }
    
    async fn task(counter: Arc<RwLock<i32>>) -> Result<(), tokio::sync::RwLockError> {
        let mut value = counter.write().await?;
        *value += 1;
        println!("Counter: {}", *value);
        Ok(())
    }

This is safe but can feel complex, especially for newcomers. `Ref<T>` simplifies this with a Python-like API, proper error handling via `Result`, and a custom error type to keep things clean.

# Introducing Ref<T>

`Ref<T>` wraps `Arc<tokio::sync::RwLock<T>>` and provides `lock` for writes and `read` for reads, using closures for a concise interface. It implements `Clone` for implicit cloning and returns `Result<_, RefError>` to handle errors robustly without exposing `tokio` internals. Here’s the implementation:

    use std::sync::Arc;
    use tokio::sync::RwLock;
    
    #[derive(Debug)]
    pub enum RefError {
        LockPoisoned,
        LockFailed(String),
    }
    
    impl std::fmt::Display for RefError {
        fn fmt(&self, f: &mut std::fmt::Formatter) -> std::fmt::Result {
            match self {
                RefError::LockPoisoned => write!(f, "Lock was poisoned"),
                RefError::LockFailed(msg) => write!(f, "Lock operation failed: {}", msg),
            }
        }
    }
    
    impl std::error::Error for RefError {}
    
    #[derive(Clone)]
    pub struct Ref<T> {
        inner: Arc<RwLock<T>>,
    }
    
    impl<T: Send + Sync> Ref<T> {
        pub fn new(value: T) -> Self {
            Ref {
                inner: Arc::new(RwLock::new(value)),
            }
        }
    
        pub async fn lock<R, F>(&self, f: F) -> Result<R, RefError>
        where
            F: FnOnce(&mut T) -> R,
        {
            let mut guard = self.inner.write().await.map_err(|_| RefError::LockPoisoned)?;
            Ok(f(&mut guard))
        }
    
        pub async fn read<R, F>(&self, f: F) -> Result<R, RefError>
        where
            F: FnOnce(&T) -> R,
        {
            let guard = self.inner.read().await.map_err(|_| RefError::LockPoisoned)?;
            Ok(f(&guard))
        }
    }

# Example Usage

Here’s the counter example using `Ref<T>` with error handling:

    use tokio;
    
    #[tokio::main]
    async fn main() -> Result<(), Box<dyn std::error::Error>> {
        let counter = Ref::new(0);
        tokio::spawn(task(counter)).await??;
        tokio::spawn(task(counter)).await??;
        Ok(())
    }
    
    async fn task(counter: Ref<i32>) -> Result<(), RefError> {
        counter.lock(|value| {
            *value += 1;
            println!("Counter: {}", *value);
        }).await?;
        counter.read(|value| {
            println!("Read-only counter: {}", value);
        }).await?;
        Ok(())
    }

And here’s an example with a shared string:

    use tokio;
    
    #[tokio::main]
    async fn main() -> Result<(), Box<dyn std::error::Error>> {
        let message = Ref::new(String::from("Hello"));
        tokio::spawn(task(message)).await??;
        tokio::spawn(task(message)).await??;
        Ok(())
    }
    
    async fn task(message: Ref<String>) -> Result<(), RefError> {
        message.lock(|value| {
            value.push_str(", Rust!");
            println!("Message: {}", value);
        }).await?;
        message.read(|value| {
            println!("Read-only message: {}", value);
        }).await?;
        Ok(())
    }

Key features:

* **Implicit Cloning**: `Ref<T>`’s `Clone` implementation allows passing it to tasks without explicit `.clone()`, similar to Python’s references.
* **Clean API**: `lock` and `read` use closures for intuitive write and read access.
* **Robust Errors**: `Result<_, RefError>` handles lock errors (e.g., poisoning) cleanly, hiding `tokio` internals.
* **Async-Optimized**: Uses `tokio::sync::RwLock` for seamless async integration.

# Why This Could Be Useful

`Ref<T>` aims to make Rust’s async concurrency more accessible, especially for Python or Node.js developers. It reduces the boilerplate of `Arc` and `RwLock` while maintaining safety. I see it being helpful for:

* **Newcomers**: Easing the transition to async Rust.
* **Prototyping**: Writing safe concurrent code quickly.
* **Python-like Workflows**: Mimicking Python’s reference-based model.

# Questions for the Community

I’d love to hear your thoughts! Here are some questions to spark discussion:

* Does `Ref<T>` seem useful for your projects, or is `Arc<tokio::sync::RwLock<T>>` sufficient?
* Are there crates that already offer this Python-inspired API? I didn’t find any with this exact approach.
* Is the `lock`/`read` naming intuitive, or would you prefer alternatives (e.g., `write`/`read`)?
* Should `Ref<T>` support other primitives (e.g., `tokio::sync::Mutex` or `std::sync::RefCell` for single-threaded use)?
* Is the `RefError` error handling clear, or could it be improved?
* **Would it be worth turning** `Ref<T>` **into a crate on** `crates.io`**?** I’m curious if this abstraction would benefit others or if it’s too specific.

Thanks for reading, and I’m excited to get feedback from the Rust community!

---

### Post 215
**r/rust** · score=0 · comments=1 · upvote_ratio=0.40 · age=448d · [permalink](https://reddit.com/r/rust/comments/1j4lyhm/learning_to_write_idiomatic_and_async_rust/)

**Learning to write Idiomatic and Async Rust**

Hi everyone, i just finished the rust programming language book and started on some personal projects to improve. Something i think about often is whether I am writing idiomatic rust, I come from an OOP background mostly developing in Python, Ruby, Java etc so this isnt as intuitive for me. Does AI tools like chatgpt, CursorAI do well in checking for such design patterns. Should I pick up Idiomatic Rust book?

Also realised that Tokio is popular for async rust. other than async programming in rust and reading from tokio.rs, was wondering how you folks got good at it, as well as common mistakes i should pay attention to

---

### Post 216
**r/rust** · score=0 · comments=9 · upvote_ratio=0.50 · age=715d · [permalink](https://reddit.com/r/rust/comments/1ddiwa3/async_api_to_processes_in_rust_without_tokio/)

**Async API to processes in Rust without tokio**

I need to do the following:

- Launch a process
- Read its output
- If the execution time is over timeout, terminate the whole endeavor

The built in API is pretty limited, i.e. I can't interruptibly read from the stdout/stderr. I.e. if I read, and the process hangs, I wasn't able to find out how to interrupt reading and kill the process.

As I see, It's possible to do the thing in tokio, but I don't want to add an  async dependency to the project since it's the only use case, and it's highly unlikely we need another one.

What are possible solutions? 

---

### Post 217
**r/rust** · score=0 · comments=1 · upvote_ratio=0.43 · age=543d · [permalink](https://reddit.com/r/rust/comments/1h3b5e4/modern_asyncrust_template_using_semanticrelease/)

**Modern async-rust template using semantic-release, Github Actions and renovate**

Hey there rust community.

I'm in the process of creating a relatively opinionated rust template repository to easily kickstart (app) projects and im looking for input....

[https://github.com/NINNiT/rust-template](https://github.com/NINNiT/rust-template)

What would YOU include or change? Do you think there is something that should be included in every project? What's your preferred way to handle rust CI/CD?

So far, i have the following things included and working:

\- \`figment\` for configuration

\- \`tokio\` and \`async-trait\` for async handling

\- \`tracing\` for logging/tracing

\- \`eyre\` for error handling

\- \`serde\` for serialization/deserialization

\- \`GitHub Actions\` for CI/CD

\- \`Dockerfile\` and \`docker\` build actions to [ghcr.io](http://ghcr.io)

\- \`semantic-release\` for versioning

\- \`renovate\` for dependency updates

---

### Post 218
**r/learnrust** · score=0 · comments=8 · upvote_ratio=0.42 · age=786d · [permalink](https://reddit.com/r/learnrust/comments/1btp4iz/how_rust_asyncawait_imporve_performance/)

**how rust async/await imporve performance?**

I know how rust async functions are compiled, but I just confused about the following problems.

Let's say we have an async function called async\_fn1. We must append '.await' to async\_fn1() to run it.

However, since we are using .await, it means the codes after 'async\_fn1().await' must wait until async\_fn1 complete. So the codes behave the same as sync function, is it right? so how async/await imporve performace?

I know in tokio we can use spawn() to avoid blocking the subsequent codes of 'async\_fn1().await', but it noly works in *MultiThread* mode, and we can just use std::thread::spwan to achieve the same goal.

So how async/await actually improve performance if we run async functions in a single thread?

thanks in advance

---

### Post 219
**r/learnrust** · score=0 · comments=1 · upvote_ratio=0.20 · age=173d · [permalink](https://reddit.com/r/learnrust/comments/1pf9my8/rust_full_stack_development_with_ai/)

**Rust full stack development with AI pair-programming for beginners**

I’ve spent the last few months heads-down on a project that pushed my Rust skills harder than anything I’ve done so far:
a fully working, production-grade FDX banking platform implemented end-to-end in Rust, plus a ~160-page write-up of everything I learned along the way.

The idea was simple: instead of yet another “isolated chapter” tutorial, I wanted a single project that forces you to deal with every real problem you hit when shipping actual systems — ownership tensions, async, Axum layers, state, security, migrations, frontends, etc.

What I ended up building:

Backend

Axum + Tokio, OpenAPI 3.1, typed request/response layers

Full FDX v6.4 Accounts API implementation

OAuth2 via Keycloak

PostgreSQL + sqlx + migrations

Tracing, secrets management, Docker workflows


Frontend

Yew + Leptos + Trunk WebAssembly stack

No JavaScript frameworks, no npm

End-to-end type safety with the backend


Process

One unexpected part:
The entire thing was built with a structured AI pair-programming workflow.
Not just “ask an LLM for code,” but actual patterns for context control, prompt libraries, safety checks for hallucinations, and techniques for keeping Rust correctness front-and-center. This alone probably cut the development time in half.


---

I’m finishing a book-length write-up based on this work (tentative title:
“Full-Stack Rust: Building Production Apps with Axum, Leptos, and AI Pair Programming.”)

Let me know if interested to be in early bird list in DM

---

### Post 220
**r/learnrust** · score=0 · comments=3 · upvote_ratio=0.43 · age=304d · [permalink](https://reddit.com/r/learnrust/comments/1mak21i/resource_to_learn_rust/)

**Resource to learn rust**

I am new to rust and i want to learn the internals or it from the beginning so i will not struggle in the future without knowing it. I am interested in web back-end frameworks. I searched in the youtube and found a course by free code camp. But it didn't cover async and other stuff. Can anyone suggest me a good resource? Thanks in advance!!

Edit:  Also suggest me resources to learn tokio and actix.

---
