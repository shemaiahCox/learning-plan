# Go engineering curriculum notes

Companion to Master Index phase `12`. The Master Index remains authoritative for official IDs, titles, and completion. Learning objectives, exercises, and assessment criteria live in `scripts/curriculum_structure_spec.json`. Prerequisites live in `scripts/curriculum_prerequisite_spec.json`.

This file holds conceptual explanations, code examples, output-prediction questions, debugging exercises, common misconceptions, and language comparisons for each official Go subtopic. It does not record learner progress.

Current stable Go referenced while writing these notes: **Go 1.27** (`go1.27.5` at the 2026-12-04 release stamp). Prefer the standard library. Distinguish language guarantees from current compiler and runtime implementation details.

Assessment uses the existing 0–2 model for recall, technical reasoning, and practical application. No scores are recorded here.

## `12.1` Go Foundations and Toolchain

### `12.1.1` Language philosophy and compilation

**Learning objective.** Explain Go's design goals and how a Go program is compiled and run.

**Concept.** Go is a compiled, statically typed language. The toolchain type-checks a package, compiles it, and links a binary. `go run` compiles to a temporary binary and executes it. The language prefers a small feature set, explicit errors, and readable packages over hidden magic.

**Example.**

```go
package main

import "fmt"

func main() {
    fmt.Println("ready")
}
```

**Predict.** If `fmt` is imported and never used, does the program print `ready`? No. The compiler rejects unused imports.

**Debug.** A file named `hello.go` with `package hello` and `func main` will not run with `go run hello.go` as a command. Command programs need `package main`.

**Misconception.** Go source is not executed line by line by an interpreter as the default model. The usual path is compile, then run.

**Comparison.** JavaScript and Python typically start from source or bytecode. PHP is usually executed per request. Go's default teaching model is a compiled binary.

**Practical exercise.** Read a tiny `package main` program, predict whether `go run` compiles first, then explain why unused imports fail the build. Example: `fmt.Println("ready")`. Misconception: Go is an interpreted scripting language like the Python REPL.

**Assessment.** Demonstrate recall of Go compilation and language philosophy; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

### `12.1.2` Installing Go and using the toolchain

**Learning objective.** Install a current Go toolchain and use `go run`, `go build`, `go install`, `go fmt`, `go vet`, and `go doc`.

**Concept.** The `go` command is the standard toolchain. `go fmt` rewrites formatting. `go vet` reports suspicious constructs. `go doc` prints package documentation. `go build` writes a binary. `go install` builds and places a command binary on the install path. Teach current stable Go; this curriculum references Go 1.27.

**Example.**

```go
go version
go fmt .
go vet .
go doc fmt.Println
go run .
go build -o hello .
```

**Predict.** After `go build -o hello .`, does `go run .` still work without that binary? Yes. `go run` compiles independently.

**Debug.** If `go` is not found, the install directory is missing from PATH. Fix PATH, then re-open the shell.

**Misconception.** `gofmt` is not optional style advice in ordinary Go work. The community default is formatted code.

**Comparison.** Python uses `python` plus optional formatters. PHP uses `php`. Go folds format, vet, test, and build into one toolchain.

**Practical exercise.** Install Go 1.27 or later, confirm `go version`, then `go fmt`, `go vet`, `go doc fmt.Println`, `go run`, and `go build` a hello program. Predict the difference between `go run` and `go build`. Misconception: `go install` is required before every local run.

**Assessment.** Demonstrate recall of the Go toolchain commands; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

### `12.1.3` Modules, go.mod, and go.sum

**Learning objective.** Create a module and explain `go.mod` and `go.sum`.

**Concept.** A module is a versioned tree of packages. `go.mod` records the module path, Go version, and dependencies. `go.sum` records cryptographic checksums for downloaded modules. New work uses modules. GOPATH is historical context, not the default project layout.

**Example.**

```go
go mod init example.com/hello

module example.com/hello

go 1.27
```

**Predict.** Does a module that imports only `fmt` create third-party `go.sum` entries? Usually no. `go.sum` matters when other modules are downloaded.

**Debug.** `package main` in a folder with no `go.mod` may still run in module-aware mode with errors about missing go.mod. Initialise the module.

**Misconception.** The module path is not required to be a live website, but it must be a stable import path you control for published modules.

**Comparison.** Python uses virtual environments and requirement files. PHP uses Composer. Go modules are built into the toolchain.

**Practical exercise.** Run `go mod init example.com/hello`, add a standard-library import, and inspect `go.mod`. Predict whether a standard-library-only module needs third-party sums. Misconception: GOPATH mode is the current default for new projects.

**Assessment.** Demonstrate recall of Go modules, go.mod, and go.sum; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

### `12.1.4` Packages, exports, and project layout

**Learning objective.** Split a command into packages, export identifiers correctly, and document them.

**Concept.** Each directory is one package. Identifiers starting with an uppercase letter are exported. Documentation comments sit immediately above the declaration and start with the name. A small command can live in `package main` with supporting packages beside it. Layout is a trade-off, not a single official tree.

**Example.**

```go
package greet

// Hello returns a greeting for name.
func Hello(name string) string {
    return "hello, " + name
}
```

**Predict.** Can `package main` call `greet.hello` if the function is declared as `hello`? No. Unexported names stay inside `greet`.

**Debug.** Import cycle or wrong package name: the directory `greet` must declare `package greet`, and `main` must import the module path plus `/greet`.

**Misconception.** Export is by capitalisation, not by a `public` keyword.

**Comparison.** JavaScript uses `export`. PHP and Python use naming or visibility keywords. Go uses identifier case.

**Practical exercise.** Build a CLI that prints a greeting from `internal/greet` or a local `greet` package. Export `Hello` and keep helpers unexported. Predict whether `hello` is visible outside the package. Misconception: a leading underscore exports a name.

**Assessment.** Demonstrate recall of packages, exported identifiers, and documentation comments; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

## `12.2` Types and Control Flow

### `12.2.1` Variables, constants, and zero values

**Learning objective.** Declare variables and constants, use short declarations, and explain zero values.

**Concept.** Go is statically typed. `var x int` creates a zero value. `:=` declares and infers. Constants can be untyped until used. Every type has a zero value: `0`, `false`, `""`, `nil` for pointers, slices, maps, channels, functions, and interfaces.

**Example.**

```go
var n int
name := "Ada"
const limit = 10
fmt.Println(n, name, limit)
```

**Predict.** What does `var n int; fmt.Println(n)` print? `0`.

**Debug.** `:=` fails if no new variable is declared on the left. Use `=` to assign existing names.

**Misconception.** Zero values are real usable values. A zero `string` is empty, not nil.

**Comparison.** JavaScript `let x` is `undefined`. Python names must be bound before use. Go locals start at the type's zero value.

**Practical exercise.** Write a program that prints the zero values of `int`, `bool`, `string`, and a pointer. Predict `var n int` before assignment. Misconception: an unassigned local `int` is `undefined` or `null`.

**Assessment.** Demonstrate recall of variables, constants, short declarations, and zero values; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

### `12.2.2` Numeric types, strings, and conversions

**Learning objective.** Choose numeric types, convert explicitly, and treat strings as immutable UTF-8 byte sequences.

**Concept.** Numeric types do not mix without conversion. Integer division truncates. Strings are immutable. `len(s)` counts bytes, not runes. `byte` is an alias for `uint8`; `rune` is an alias for `int32`.

**Example.**

```go
count := 1
total := 2
fmt.Println(float64(count) / float64(total))
fmt.Println(len("Go"))
```

**Predict.** What is `fmt.Println(1 / 2)`? `0`.

**Debug.** `var x int = 1.5` does not compile. Convert or use a float type.

**Misconception.** A Go string is not a sequence of user-perceived characters. Indexing yields a byte.

**Comparison.** JavaScript numbers are IEEE floats by default. Python 3 `/` is true division. Go keeps integer and float types distinct.

**Practical exercise.** Convert an `int` count to `float64` before division, then print a string's byte length. Predict `1 / 2` with integers. Misconception: Go converts numbers automatically in mixed expressions.

**Assessment.** Demonstrate recall of numeric types, strings, and explicit conversion; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

### `12.2.3` Conditionals, loops, and range

**Learning objective.** Write `if`, `switch`, `for`, and `range`, including Go 1.22+ loop-variable semantics.

**Concept.** Go has one loop keyword: `for`. `if` and `switch` do not need parentheses. `switch` does not fall through unless `fallthrough` is used. `range` walks arrays, slices, maps, strings, channels, integers, and functions. Since Go 1.22, each iteration has its own loop variables.

**Example.**

```go
for i, name := range []string{"a", "b"} {
    fmt.Println(i, name)
}
for i := range 3 {
    fmt.Println(i)
}
```

**Predict.** Does a Go `switch` case fall through to the next case by default? No.

**Debug.** A C-style `while (x)` does not compile. Write `for x`.

**Misconception.** `range` over a string yields the starting byte index and a rune, not a byte.

**Comparison.** JavaScript `for...of` and Python `for` are closest to Go `range`. Go has no `while`.

**Practical exercise.** Validate a score with `if` and `switch`, then range over a slice and `for i := range 3`. Predict the loop-variable capture in a goroutine on current Go. Misconception: Go has a `while` keyword.

**Assessment.** Demonstrate recall of if, switch, for, and range; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

### `12.2.4` Scope, shadowing, and input validation

**Learning objective.** Identify block scope and shadowing, then validate command-line input.

**Concept.** Names are scoped to blocks. `:=` can redeclare if at least one name is new, which can shadow an outer `err`. Validate input at the boundary and return a clear error instead of panicking on bad user data.

**Example.**

```go
n, err := strconv.Atoi(os.Args[1])
if err != nil {
    fmt.Fprintln(os.Stderr, "need a number")
    os.Exit(2)
}
```

**Predict.** If outer `err` is nil and inner `if x, err := f(); err != nil` uses `:=`, which `err` does the inner block see? The inner `err`.

**Debug.** A validator that calls `os.Exit` from a library function is hard to test. Return an error from the library and exit only in `main`.

**Misconception.** Shadowing is legal. It is still a common source of ignored errors.

**Comparison.** JavaScript `let` is block-scoped. Python assignment can surprise with local vs global. Go shadowing often appears with `:=` and `err`.

**Practical exercise.** Build a CLI that rejects a missing or non-numeric argument. Create a shadowed `err` with `:=` inside `if` and explain the bug. Misconception: inner `:=` always assigns the outer variable.

**Assessment.** Demonstrate recall of scope, shadowing, and input validation; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

## `12.3` Functions and Error Handling

### `12.3.1` Functions, multiple returns, and variadics

**Learning objective.** Declare functions with parameters, multiple returns, named results, and variadic arguments.

**Concept.** Functions are declared with `func`. Multiple returns are ordinary values, commonly `(result, error)`. Named results can be used with a bare `return`, but explicit returns stay clearer in short functions. Variadic parameters use `...`.

**Example.**

```go
func div(a, b int) (int, error) {
    if b == 0 {
        return 0, errors.New("division by zero")
    }
    return a / b, nil
}
```

**Predict.** If `q, _ := div(4, 0)` ignores the error, what is `q`? `0`, and the failure is hidden.

**Debug.** A function that returns only the quotient and panics on zero is harder to compose. Return an error.

**Misconception.** Named results are not required. They are a tool, not the default style for every function.

**Comparison.** JavaScript and Python usually return one value or throw. PHP can return mixed values. Go makes the error a normal return.

**Practical exercise.** Write `div(a, b int) (int, error)` and a variadic `sum(nums ...int) int`. Predict the result of ignoring the error return. Misconception: Go functions return exceptions by default.

**Assessment.** Demonstrate recall of function declarations, multiple returns, and variadics; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

### `12.3.2` Closures, recursion, and defer

**Learning objective.** Use anonymous functions, closures, recursion, and `defer` for cleanup.

**Concept.** Functions are values. A closure captures surrounding variables. Recursion needs a base case. `defer` schedules a call to run when the surrounding function returns, last deferred first. Use `defer` for cleanup such as closing files.

**Example.**

```go
func main() {
    defer fmt.Println("first deferred")
    defer fmt.Println("second deferred")
    fmt.Println("running")
}
```

**Predict.** What is the print order? `running`, then `second deferred`, then `first deferred`.

**Debug.** Deferring `file.Close` in a loop without a nested function can delay cleanup until the outer function returns. Close per iteration or defer inside a helper.

**Misconception.** `defer` arguments are evaluated immediately; only the call is delayed.

**Comparison.** JavaScript closures are familiar from `1.3`. Go adds `defer`, which is closer to structured cleanup than a `finally` block in every caller.

**Practical exercise.** Write a closure that counts calls, a recursive factorial with a base case, and `defer` to close a resource. Predict `defer` order. Misconception: `defer` runs when the surrounding block ends rather than when the function returns.

**Assessment.** Demonstrate recall of closures, recursion, and defer; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

### `12.3.3` Error values, wrapping, Is, and As

**Learning objective.** Return, wrap, and inspect errors with `errors.Is` and `errors.As`.

**Concept.** An error is a value implementing `Error() string`. Propagate errors; do not ignore them. Wrap with `%w` to keep the chain. `errors.Is` matches a target in the chain. `errors.As` extracts a typed error. Go 1.27 vet warns when `%w` wraps a pointer whose type implements `error` in a surprising way.

**Example.**

```go
if err != nil {
    return fmt.Errorf("load config: %w", err)
}
```

**Predict.** After wrapping `ErrNotFound`, does `err == ErrNotFound` stay true? Not after wrapping. Use `errors.Is`.

**Debug.** Using `%v` instead of `%w` prints the cause but breaks `errors.Is`.

**Misconception.** `panic` is not the ordinary error path for missing files or bad input.

**Comparison.** Python and PHP exceptions unwind the stack. Go errors stay in the return path unless the program panics.

**Practical exercise.** Wrap a sentinel with `fmt.Errorf("...: %w", err)`, then detect it with `errors.Is`. Define a custom error type and recover it with `errors.As`. Misconception: comparing wrapped errors with `==` is reliable.

**Assessment.** Demonstrate recall of error values, wrapping, errors.Is, and errors.As; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

### `12.3.4` Panic, recover, and idiomatic handling

**Learning objective.** Reserve `panic` and `recover` for truly exceptional cases and handle ordinary failures with errors.

**Concept.** `panic` stops ordinary flow. `recover` can catch a panic only in a deferred function. Idiomatic libraries return errors. Use panic for programmer bugs or impossible states, not for expected validation failures. Build a small data-processing package that returns wrapped errors.

**Example.**

```go
func ParseAge(s string) (int, error) {
    n, err := strconv.Atoi(s)
    if err != nil {
        return 0, fmt.Errorf("age: %w", err)
    }
    if n < 0 {
        return 0, errors.New("age: negative")
    }
    return n, nil
}
```

**Predict.** If `ParseAge` panics on bad input, can a caller use `if err != nil`? No. The caller never receives an error value.

**Debug.** A deferred `recover` that swallows every panic hides bugs. Recover only at a process boundary, and log the failure.

**Misconception.** Returning `nil, nil` for a missing record is ambiguous. Prefer a sentinel or typed error.

**Comparison.** PHP and Python often throw on invalid input. Go callers expect to inspect an error value.

**Practical exercise.** Write a package function that returns errors for bad records, and a `main` that prints the error and exits non-zero. Show why `recover` in a library is rarely the right API. Misconception: every error should be recovered into a zero value.

**Assessment.** Demonstrate recall of panic, recover, and idiomatic error handling; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

## `12.4` Data Structures and Strings

### `12.4.1` Arrays, slices, length, and capacity

**Learning objective.** Distinguish arrays from slices and explain length, capacity, and the backing array.

**Concept.** An array's length is part of its type. A slice is a descriptor: pointer, length, and capacity over a backing array. Shared DSA array costs stay in `2.2`. This lesson teaches Go's slice header and growth.

**Example.**

```go
a := [3]int{1, 2, 3}
s := a[:]
fmt.Println(len(s), cap(s))
s[0] = 9
fmt.Println(a[0])
```

**Predict.** After `s[0] = 9`, what is `a[0]`? `9`, because `s` shares `a`'s storage.

**Debug.** Passing an array copies it. Passing a slice copies the header, not the elements.

**Misconception.** `cap` is not the same as `len`. Capacity is how far the slice can grow before a new backing array is needed.

**Comparison.** JavaScript arrays and Python lists are growable objects. Go separates fixed arrays from slice views.

**Practical exercise.** Create `a := [3]int{1, 2, 3}` and `s := a[:]`, print `len` and `cap`, then append until growth. Predict whether changing `s[0]` changes `a`. Misconception: a slice is a fully independent copy of its elements.

**Assessment.** Demonstrate recall of arrays, slices, length, and capacity; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

### `12.4.2` Append, copy, and slice aliasing

**Learning objective.** Use `append` and `copy` safely and predict aliasing after reslice or growth.

**Concept.** `append` may reuse the backing array or allocate a new one. The returned slice must be kept. Two slices can alias. `copy` copies elements into existing length. Full slice expressions can limit capacity to reduce accidental aliasing.

**Example.**

```go
s := make([]int, 2, 4)
s = append(s, 3)
t := s[:1]
t = append(t, 9)
fmt.Println(s)
```

**Predict.** If `s` had spare capacity, can `append(t, 9)` change `s[1]`? Yes, until a new backing array is allocated.

**Debug.** `append(s, x)` without assigning the result loses the new length, and may lose the new array.

**Misconception.** A reslice is not a deep copy.

**Comparison.** Python `list.append` mutates the list object. Go `append` returns a possibly new slice header.

**Practical exercise.** Append to a slice that still has spare capacity, then append past capacity, and show when the original array stops changing. Copy into an independent slice. Misconception: `append` always mutates the caller's slice header.

**Assessment.** Demonstrate recall of append, copy, and slice aliasing; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

### `12.4.3` Maps and lookup

**Learning objective.** Declare maps, use lookup with the comma-ok form, and iterate without assuming order.

**Concept.** Maps are unordered hash tables. The zero value of a map is nil; reads on a nil map return zero values, writes panic. Shared hashing concepts stay in `2.3`. This lesson teaches Go lookup, mutation, iteration, and the later concurrency restriction.

**Example.**

```go
counts := map[string]int{}
counts["go"]++
v, ok := counts["rust"]
fmt.Println(v, ok)
```

**Predict.** What does a missing key return for `map[string]int`? `0, false` with comma-ok.

**Debug.** Writing to a nil map panics. Initialise with `make` or a literal.

**Misconception.** Map iteration order is not insertion order and must not be relied on.

**Comparison.** Python dict preserves insertion order as a language guarantee in current Python. Go maps do not.

**Practical exercise.** Count words in a slice with `map[string]int`. Use `v, ok := m[k]` to distinguish missing from zero. Predict iteration order. Misconception: maps are safe for concurrent writes.

**Assessment.** Demonstrate recall of map declaration, lookup, mutation, and iteration; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

### `12.4.4` Structs, runes, UTF-8, and builders

**Learning objective.** Define structs, process Unicode text with runes, and build strings efficiently.

**Concept.** Structs group fields and are values unless addressed. String range yields runes. Invalid UTF-8 still ranges with replacement runes. Repeated `+` on strings allocates; `strings.Builder` is the usual efficient builder. Struct assignment copies field values.

**Example.**

```go
type User struct {
    Name string
    Age  int
}
u := User{Name: "Ada", Age: 36}
for i, r := range "café" {
    fmt.Println(i, r)
}
```

**Predict.** Is `len("café")` equal to 4? No. `é` is two UTF-8 bytes, so length is 5.

**Debug.** Comparing structs works only if all fields are comparable. A struct with a slice field cannot use `==`.

**Misconception.** Go source is UTF-8, but string indexing is still by byte.

**Comparison.** Python 3 strings are Unicode code points at the language level. Go strings are bytes with UTF-8 as the conventional encoding.

**Practical exercise.** Define a `User` struct, range a UTF-8 string, and concatenate with `strings.Builder`. Predict `len` versus rune count for `"café"`. Misconception: `s[i]` returns a character.

**Assessment.** Demonstrate recall of structs, runes, UTF-8, and string builders; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

## `12.5` Pointers, Methods and Interfaces

### `12.5.1` Pointers and address operations

**Learning objective.** Take addresses, dereference pointers, and explain when a copy is independent.

**Concept.** A pointer holds the address of a value. `&x` takes an address. `*p` dereferences. The zero pointer is `nil`. Most values are copied on assignment and argument passing. Pointers share the underlying value. There is no pointer arithmetic in ordinary Go.

**Example.**

```go
func increment(n *int) {
    *n = *n + 1
}
```

**Predict.** If `increment` takes `int` by value, does the caller's variable change? No.

**Debug.** Dereferencing a nil pointer panics. Check for nil when absence is valid.

**Misconception.** Slices and maps already contain references to storage. Pointers are still needed for mutating a struct or distinguishing nil.

**Comparison.** JavaScript objects and Python instances are shared by reference. Go structs copy unless you pass a pointer.

**Practical exercise.** Write `increment(n *int)` and a value version that fails to change the caller. Predict `new(int)` zero value. Misconception: every Go value is a reference like a Python object.

**Assessment.** Demonstrate recall of pointers, addresses, and dereference; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

### `12.5.2` Methods, receivers, and method sets

**Learning objective.** Declare value and pointer receivers and explain method sets.

**Concept.** A method is a function with a receiver. Value receivers copy the receiver. Pointer receivers can mutate. Method sets decide which methods a type and its pointer implement. Consistency matters: if any method needs a pointer receiver, pointer receivers are usually used throughout.

**Example.**

```go
type Rect struct{ W, H float64 }

func (r Rect) Area() float64 { return r.W * r.H }
func (r *Rect) Scale(f float64) { r.W *= f; r.H *= f }
```

**Predict.** Can a non-addressable `Rect{2, 3}` call `Scale`? No. A pointer method needs an addressable value or a pointer.

**Debug.** A value receiver that mutates a field changes only the copy.

**Misconception.** Go has methods without classes. Types, including named non-structs, can have methods.

**Comparison.** PHP and Python bind methods to instances. JavaScript methods depend on `this`. Go receivers are explicit parameters in method form.

**Practical exercise.** Add `Area()` with a value receiver and `Scale()` with a pointer receiver. Predict whether a value can call a pointer method when addressable. Misconception: Go methods live on classes.

**Assessment.** Demonstrate recall of methods, receivers, and method sets; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

### `12.5.3` Interfaces, nil values, and type switches

**Learning objective.** Implement interfaces implicitly, inspect interface values, and avoid typed-nil pitfalls.

**Concept.** A type implements an interface by having the methods. No `implements` keyword is required. An interface value holds a dynamic type and value. A nil interface is not the same as an interface containing a typed nil. Type assertions and type switches inspect the dynamic type.

**Example.**

```go
type Speaker interface{ Speak() string }

var s Speaker
fmt.Println(s == nil)
```

**Predict.** If `var p *bytes.Buffer = nil; var err error = p`, is `err == nil`? No. The interface has a dynamic type.

**Debug.** Returning `(*MyError)(nil)` as `error` makes `if err != nil` true. Return a nil `error` instead.

**Misconception.** Interfaces are not base classes. They describe behaviour.

**Comparison.** PHP and Python often use duck typing at runtime. Go interfaces are checked statically, with dynamic values at runtime.

**Practical exercise.** Define `Speaker` with `Speak() string`, implement it on two types, then return a typed nil pointer as `error` and show the nil check bug. Use a type switch. Misconception: an interface holding a nil pointer is itself nil.

**Assessment.** Demonstrate recall of interfaces, nil interface values, assertions, and type switches; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

### `12.5.4` Embedding, composition, and interface design

**Learning objective.** Compose types with embedding and design small interfaces at the consumer.

**Concept.** Go has no class inheritance. Embedding promotes fields and methods. Composition plus interfaces is the usual reuse model. Accept interfaces, return structs, and keep interfaces small. Inject dependencies through constructors or function parameters.

**Example.**

```go
type Store interface {
    Get(id string) (string, error)
}

type App struct{ store Store }

func NewApp(store Store) *App { return &App{store: store} }
```

**Predict.** If `App` embeds `Store`, does that make `App` a subclass of the store implementation? No. It promotes methods.

**Debug.** A large interface that lists every method of a concrete type is hard to fake in tests. Split by consumer need.

**Misconception.** Embedding does not create an is-a class hierarchy.

**Comparison.** JavaScript, PHP, and Python use class inheritance. Go uses composition and implicit interfaces.

**Practical exercise.** Build a small app that stores data behind a `Store` interface and injects a memory implementation. Embed a mutex or helper only when the outer type should promote methods. Misconception: embedding is class inheritance.

**Assessment.** Demonstrate recall of embedding, composition, dependency injection, and interface design; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

## `12.6` Packages and API Design

### `12.6.1` Package organisation and internal packages

**Learning objective.** Organise packages around responsibilities and hide helpers with `internal`.

**Concept.** Packages should have a clear purpose. `internal` packages can be imported only by code rooted at the parent of `internal`. Module boundaries control versioning and imports. Prefer a layout the team can explain over a cargo-cult tree.

**Example.**

```go
example.com/hello
  go.mod
  main.go
  greet/greet.go
  internal/norm/norm.go
```

**Predict.** Can module `example.com/other` import `example.com/hello/internal/norm`? No.

**Debug.** A package named `util` that collects unrelated helpers becomes a dumping ground. Split by responsibility.

**Misconception.** `internal` is not a security boundary against a determined reader of source. It is an import rule.

**Comparison.** Python packages use directories and `__init__`. PHP uses namespaces and Composer autoload. Go uses directories, module paths, and `internal`.

**Practical exercise.** Refactor the CLI into `cmd` or `main`, a public package, and an `internal` helper. Predict whether another module can import `internal`. Misconception: every folder needs a `src` tree.

**Assessment.** Demonstrate recall of package organisation and internal packages; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

### `12.6.2` Dependency direction and import cycles

**Learning objective.** Keep dependencies pointing toward stable packages and break import cycles.

**Concept.** Go forbids import cycles. Place interfaces near the consumer when that keeps the dependency arrow toward the abstraction. High-level packages should not force low-level packages to import them.

**Example.**

```go
// store imports nothing from app
// app imports store
```

**Predict.** If `a` imports `b` and `b` imports `a`, does the program compile? No.

**Debug.** A cycle often means two packages share a type that belongs in a third package.

**Misconception.** Putting every interface in a central `interfaces` package is not required and can create extra coupling.

**Comparison.** JavaScript modules can sometimes cycle at runtime. Go rejects cycles at compile time.

**Practical exercise.** Create two packages that import each other, observe the compiler error, then extract a third package or an interface. Misconception: Go allows import cycles if names are qualified.

**Assessment.** Demonstrate recall of dependency direction and import cycles; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

### `12.6.3` Public APIs, errors, and compatibility

**Learning objective.** Design a public API with stable names, documented errors, and compatibility in mind.

**Concept.** Exported names are the contract. Adding a field or method can be compatible; renaming or changing meaning is not. Document sentinel errors. Semantic import versioning uses `/v2` and later in the module path. Keep constructors returning pointers or values consistently.

**Example.**

```go
// Open opens path for reading.
func Open(path string) (*File, error)
```

**Predict.** If you rename exported `Hello` to `Greet`, do existing importers still compile? No.

**Debug.** Returning an unexported error type as `error` is fine. Returning an unexported struct that callers must name is not.

**Misconception.** Compatibility is about importers, not only about your own tests.

**Comparison.** Python can keep compatibility by convention. Go's exported names make the public surface mechanically visible.

**Practical exercise.** Export a small package API, return wrapped errors, and avoid leaking internal types. Predict the effect of renaming an exported function. Misconception: unexported fields make a struct unusable to other packages.

**Assessment.** Demonstrate recall of public APIs, error API design, and compatibility; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

### `12.6.4` Documentation and layout trade-offs

**Learning objective.** Write package comments and choose a layout that matches the module's size.

**Concept.** Package comments start with `Package name`. Examples in `_test.go` files can be run by `go test`. Layout should serve the module: a library, a command, or both. Refactor the small application into maintainable packages without adding empty layers.

**Example.**

```go
// Package greet builds greeting text.
package greet
```

**Predict.** Does `go doc greet` show unexported helpers? No. It shows exported names and package docs.

**Debug.** A comment separated from the declaration by a blank line is not a doc comment.

**Misconception.** More directories do not automatically mean better design.

**Comparison.** Python docstrings and PHPDoc are comments with conventions. Go doc comments are consumed by `go doc` and pkg.go.dev.

**Practical exercise.** Add a package comment and runnable example, then `go doc` the package. Compare a single-package module with a multi-package module. Misconception: every project must copy a large official layout.

**Assessment.** Demonstrate recall of package documentation and layout trade-offs; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

## `12.7` Generics and Reflection

### `12.7.1` Type parameters, constraints, and inference

**Learning objective.** Write generic functions with type parameters, constraints, and inference.

**Concept.** Type parameters appear in square brackets. Constraints are interfaces that may include type sets with `~` underlying types. `any` is `interface{}`. Inference often fills type arguments from function arguments. Go 1.27 also allows generic methods, with the restriction that interface methods cannot declare type parameters.

**Example.**

```go
func First[T any](items []T) (T, bool) {
    var zero T
    if len(items) == 0 {
        return zero, false
    }
    return items[0], true
}
```

**Predict.** Can `First` be called as `First([]int{1, 2})` without writing `[int]`? Yes, inference usually works.

**Debug.** A constraint that is too tight rejects valid callers. A constraint that is too loose cannot use operations such as `<`.

**Misconception.** `comparable` is not the same as ordered. Maps keys need comparable; sorting needs an ordered constraint.

**Comparison.** Python type hints are optional and not enforced at runtime by default. Go generics are compile-time.

**Practical exercise.** Write `func Map[T, U any](in []T, f func(T) U) []U` and a `comparable` lookup. Predict when inference fails. Misconception: generics replace every interface.

**Assessment.** Demonstrate recall of type parameters, constraints, and inference; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

### `12.7.2` Generic functions and collections

**Learning objective.** Implement and test a reusable generic collection.

**Concept.** Generic types carry type parameters on the type name. Methods on generic types use the receiver's type arguments. Go 1.27 generic methods can add extra type parameters on the method itself. Collections that need equality require `comparable`.

**Example.**

```go
type Set[T comparable] struct {
    items map[T]struct{}
}

func (s *Set[T]) Add(v T) { s.items[v] = struct{}{} }
```

**Predict.** Can `Set[[]int]` compile? No. Slices are not comparable.

**Debug.** A nil map inside a generic set still panics on write. Initialise in the constructor.

**Misconception.** Generics do not remove the need to choose a constraint that matches the operations.

**Comparison.** Python can put any hashable object in a set at runtime. Go checks comparability at compile time.

**Practical exercise.** Implement `Set[T comparable]` with `Add`, `Has`, and `Len`, then write table tests. Predict the zero value of a missing type argument. Misconception: a generic type can use `==` on any `T`.

**Assessment.** Demonstrate recall of generic functions and collections; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

### `12.7.3` Reflection and safety

**Learning objective.** Inspect types with reflection only when the static type is unknown, and handle invalid values.

**Concept.** Reflection inspects types and values at runtime. It is powerful and easy to misuse. Check `IsValid`, kinds, and settability. Prefer ordinary types, interfaces, or generics when they suffice. Reflection can panic if you call the wrong method on a value.

**Example.**

```go
v := reflect.ValueOf(User{Name: "Ada"})
fmt.Println(v.Kind(), v.FieldByName("Name"))
```

**Predict.** Is `reflect.ValueOf(nil)` valid? No. The interface value is nil, so the reflected value is invalid.

**Debug.** Calling `Interface()` on an unexported field can panic. Stay within exported, settable values.

**Misconception.** Reflection does not bypass the type system for ordinary application code in a safe way.

**Comparison.** Python and JavaScript reflection is common. Go treats reflection as a specialised tool.

**Practical exercise.** Write a function that prints a value's kind and rejects non-structs. Predict `reflect.ValueOf(nil).IsValid()`. Misconception: reflection is the default way to write reusable code.

**Assessment.** Demonstrate recall of reflection and reflection safety; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

### `12.7.4` Interfaces versus generics

**Learning objective.** Choose interfaces or generics for a stated reuse problem.

**Concept.** Use interfaces when callers supply behaviour. Use generics when the algorithm is the same across types and the operations are known at compile time. Combining both is common: a generic function can accept an interface constraint.

**Example.**

```go
func PrintAll(items []fmt.Stringer) {
    for _, item := range items {
        fmt.Println(item.String())
    }
}
```

**Predict.** If a function only calls `Write([]byte)`, is a generic type parameter required? No. `io.Writer` is enough.

**Debug.** A generic function that immediately type-switches on `any` probably wanted an interface or separate functions.

**Misconception.** Generics are not a replacement for small behavioural interfaces.

**Comparison.** Python often uses duck typing for both cases. Go splits behavioural contracts from type-parameter algorithms.

**Practical exercise.** Rewrite a printer that only needs `String()` as an interface, and a `Keys` helper as a generic function. Explain the choice. Misconception: every interface should become a type parameter.

**Assessment.** Demonstrate recall of choosing interfaces or generics; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

## `12.8` Memory and Runtime

### `12.8.1` Stack, heap, and escape analysis

**Learning objective.** Explain stack and heap as implementation concepts and read a simple escape-analysis report.

**Concept.** The Go spec defines lifetime and visibility, not a required stack or heap. Current gc compilers use stacks and a garbage-collected heap. Escape analysis decides whether a value can stay on the stack. Reports are implementation details of the current compiler.

**Example.**

```go
func ptr() *int {
    n := 1
    return &n
}
```

**Predict.** Does returning `&n` from `ptr` require `n` to outlive the call? Yes. Current compilers typically heap-allocate it.

**Debug.** Optimising from an escape report without a benchmark is guesswork.

**Misconception.** A pointer does not automatically mean heap allocation in every case.

**Comparison.** Python objects are heap-managed by the interpreter. Go can keep many values on the stack when they do not escape.

**Practical exercise.** Build with `go build -gcflags=-m` and find a value that escapes. Predict whether returning a pointer to a local always allocates on the heap in every implementation. Misconception: the language spec requires a particular stack layout.

**Assessment.** Demonstrate recall of stack, heap, and escape analysis; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

### `12.8.2` Allocations, garbage collection, and lifetime

**Learning objective.** Describe allocation, garbage collection, and memory lifetime without treating GC as manual free.

**Concept.** Allocation creates storage. The garbage collector reclaims unreachable heap objects. Lifetime is determined by reachability, not by leaving a scope in the source if a pointer escaped. Reuse can reduce allocation; measure first. GC pacing is an implementation detail.

**Example.**

```go
func BenchmarkJoin(b *testing.B) {
    for b.Loop() {
        _ = strings.Repeat("x", 64)
    }
}
```

**Predict.** If a function returns a slice of a local array, can that array be collected immediately after return? No. The slice keeps it reachable.

**Debug.** A cache that never deletes keys keeps objects reachable and looks like a leak.

**Misconception.** Go has no `free`. Lifetime follows reachability.

**Comparison.** PHP request lifetime often ends with the request. Go servers keep a process alive, so reachability matters across requests.

**Practical exercise.** Write a benchmark that allocates in a loop, then reuse a buffer and compare. Explain that unreachable memory becomes eligible for collection. Misconception: setting a pointer to nil immediately frees memory.

**Assessment.** Demonstrate recall of allocations, garbage collection, and lifetime; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

### `12.8.3` Slice, map, and interface representation

**Learning objective.** Describe slice headers, map concepts, and interface values, separating guarantees from implementation.

**Concept.** A slice header is pointer, length, and capacity. Maps are reference-like tables; the exact bucket layout is an implementation detail. An interface value holds type information and a value. Copying a map or slice copies the descriptor, not a deep clone.

**Example.**

```go
s := []int{1, 2}
t := s
t[0] = 9
fmt.Println(s[0])
var w io.Writer = os.Stdout
fmt.Printf("%T\n", w)
```

**Predict.** After `t := s; t[0] = 9`, what is `s[0]`? `9`.

**Debug.** Appending to `t` may or may not affect `s`, depending on capacity. Header copy is not element copy.

**Misconception.** You cannot rely on map iteration order or internal bucket structure.

**Comparison.** Python list assignment aliases the same list object. Go slice assignment aliases the same backing array through a copied header.

**Practical exercise.** Show that copying a slice copies the header, then mutate an element. Inspect an interface value's dynamic type with `%T`. Misconception: the spec defines map bucket layout.

**Assessment.** Demonstrate recall of slice, map, and interface representation; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

### `12.8.4` Scheduler fundamentals and the memory model

**Learning objective.** Explain goroutine scheduling at a high level and the happens-before rules of the Go memory model.

**Concept.** The runtime multiplexes goroutines onto OS threads. Scheduling order is not a language guarantee. The memory model defines when a read is guaranteed to observe a write. Unsynchronised conflicting accesses are a data race and have undefined results. Use channels, mutexes, or atomics to synchronise.

**Example.**

```go
// unsynchronised: one goroutine writes x, another reads x
// this is a data race unless a happens-before edge exists
```

**Predict.** If a test passes once, is an unsynchronised shared write defined? No.

**Debug.** Adding `time.Sleep` to hide a race does not create happens-before.

**Misconception.** Absence of a crash is not evidence of correct synchronisation.

**Comparison.** JavaScript's event loop is single-threaded for ordinary JS. Go programs can run goroutines in parallel and need explicit synchronisation.

**Practical exercise.** Read the memory model summary and identify a data race that is not a guaranteed crash. Predict whether unsynchronised writes are defined. Misconception: a data race is acceptable if tests usually pass.

**Assessment.** Demonstrate recall of runtime scheduling fundamentals and the Go memory model; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

## `12.9` Concurrency

### `12.9.1` Goroutines and lifecycle

**Learning objective.** Start goroutines and account for their lifecycle.

**Concept.** Concurrency is dealing with many tasks. Parallelism is running them at the same time. A goroutine is a lightweight concurrent function managed by the runtime. When `main` returns, the program exits even if other goroutines are still running. Every started goroutine needs a planned end.

**Example.**

```go
done := make(chan struct{})
go func() {
    fmt.Println("work")
    close(done)
}()
<-done
```

**Predict.** If `main` starts a goroutine and returns without waiting, must the print happen? No.

**Debug.** Fire-and-forget goroutines in a server leak when requests end. Tie them to cancellation and wait.

**Misconception.** `go f()` does not wait for `f`.

**Comparison.** JavaScript async callbacks resume on the event loop. Go goroutines can run in parallel and need explicit joins.

**Practical exercise.** Start a goroutine that prints, then wait with a channel or WaitGroup so `main` does not exit first. Predict what happens if `main` returns immediately. Misconception: a goroutine is an OS thread.

**Assessment.** Demonstrate recall of goroutines and goroutine lifecycle; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

### `12.9.2` Channels, select, and closing

**Learning objective.** Use buffered and unbuffered channels, direction, `select`, and close.

**Concept.** Channels communicate values. Unbuffered sends wait for a receiver. Buffered sends wait only when the buffer is full. Directional types document send or receive. `select` waits on multiple operations. Close a channel from the sender side when no more values will be sent. Receiving from a closed channel yields zero values.

**Example.**

```go
ch := make(chan int)
go func() { ch <- 7 }()
fmt.Println(<-ch)
```

**Predict.** Does an unbuffered send complete before a receiver is ready? No.

**Debug.** Closing a channel twice panics. Sending on a closed channel panics. The sender should close.

**Misconception.** A nil channel blocks forever in send or receive. That is useful in `select`, and surprising otherwise.

**Comparison.** Python queues and JavaScript promises move values differently. Go channels combine communication and synchronisation.

**Practical exercise.** Send on an unbuffered channel from a goroutine, receive in `main`, then close a jobs channel and range until closed. Predict a send on a full unbuffered channel. Misconception: closing a channel is required for garbage collection.

**Assessment.** Demonstrate recall of channels, select, direction, and closing; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

### `12.9.3` WaitGroups, mutexes, and atomics

**Learning objective.** Protect shared state with WaitGroup, Mutex, RWMutex, and atomics.

**Concept.** `WaitGroup` waits for a set of goroutines. A mutex protects shared memory. `RWMutex` allows concurrent readers. Atomics suit simple counters and flags. Choose one synchronisation style per piece of state. Do not copy a mutex after first use.

**Example.**

```go
var mu sync.Mutex
var n int
mu.Lock()
n++
mu.Unlock()
```

**Predict.** Are concurrent unsynchronised `n++` operations safe? No.

**Debug.** Forgetting `Unlock` deadlocks later lockers. `defer mu.Unlock()` after a successful lock is the usual pattern.

**Misconception.** RWMutex is not automatically faster. Measure contention.

**Comparison.** Python has a GIL for many bytecode operations, which is not a substitute for Go's explicit sharing rules.

**Practical exercise.** Increment a counter from several goroutines first without a lock, then with `sync.Mutex` or `atomic.Int64`. Predict the race detector result. Misconception: a mutex is unnecessary if increments look simple.

**Assessment.** Demonstrate recall of WaitGroups, mutexes, RWMutex, and atomics; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

### `12.9.4` Context, cancellation, and timeouts

**Learning objective.** Propagate cancellation, deadlines, and timeouts with `context`.

**Concept.** `context.Context` carries cancellation and deadlines across API boundaries. `WithCancel`, `WithTimeout`, and `WithDeadline` return a cancel function that must be called. Work should observe `Done` and return. Cancellation is cooperative.

**Example.**

```go
ctx, cancel := context.WithTimeout(context.Background(), 50*time.Millisecond)
defer cancel()
select {
case <-time.After(time.Second):
case <-ctx.Done():
    fmt.Println(ctx.Err())
}
```

**Predict.** After the timeout, what is `ctx.Err()`? `context.DeadlineExceeded`.

**Debug.** Forgetting `cancel` can keep timers and parent links alive longer than needed.

**Misconception.** A cancelled context does not unwind the stack like an exception.

**Comparison.** JavaScript AbortController is a similar cancellation signal. Go context is the standard library convention.

**Practical exercise.** Start work with `context.WithTimeout`, select on `ctx.Done()`, and return `ctx.Err()`. Predict the error after timeout. Misconception: cancelling a context kills a goroutine immediately.

**Assessment.** Demonstrate recall of context cancellation, deadlines, and timeouts; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

### `12.9.5` Races, deadlocks, leaks, and safe shutdown

**Learning objective.** Detect races, deadlocks, and leaks, then shut down concurrent work safely.

**Concept.** A data race is unsynchronised conflicting access. A deadlock waits forever. A leak is a goroutine that never exits. The race detector finds races that occur in the tested execution. Safe shutdown cancels work, unblocks channels, and waits for goroutines.

**Example.**

```go
go test -race ./...
```

**Predict.** If two goroutines lock `a` then `b`, and `b` then `a`, can they wait forever? Yes.

**Debug.** A receive with no sender and no close leaks the receiver. Close or cancel.

**Misconception.** The race detector cannot report a race that the test never executes.

**Comparison.** Database deadlocks in `3.14` are a related idea. Go deadlocks happen with mutexes and channels too.

**Practical exercise.** Run `go test -race` on a racy counter, fix it, then write a shutdown that cancels context and waits. Predict a deadlock from two mutexes locked in opposite order. Misconception: the race detector finds every concurrency bug.

**Assessment.** Demonstrate recall of races, deadlocks, goroutine leaks, and safe shutdown; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

### `12.9.6` Worker pools, pipelines, and backpressure

**Learning objective.** Build a worker pool and pipeline with fan-out, fan-in, backpressure, and cancellation.

**Concept.** A worker pool reuses a fixed number of goroutines. Pipelines pass values through stages. Fan-out distributes work; fan-in merges results. Backpressure slows producers when consumers are busy, usually with bounded channels or context. Propagate cancellation through every stage.

**Example.**

```go
jobs := make(chan Job, 8)
for i := 0; i < 4; i++ {
    go worker(ctx, jobs, results)
}
```

**Predict.** If producers start a new goroutine per item with no bound, what limits memory? Nothing reliable.

**Debug.** Closing the results channel before workers finish panics or drops work. Wait, then close.

**Misconception.** Buffering every stage without bound hides overload until memory fails.

**Comparison.** Queue systems in `6.9` apply backpressure across processes. This lesson applies it inside one Go process.

**Practical exercise.** Implement a bounded worker pool that processes jobs, stops on context cancel, and does not leak. Predict what happens if producers ignore a full jobs channel. Misconception: unbounded goroutines per item are a pool.

**Assessment.** Demonstrate recall of worker pools, pipelines, fan-out, fan-in, and backpressure; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

## `12.10` Standard Library and I/O

### `12.10.1` Readers, writers, files, and bufio

**Learning objective.** Use `io.Reader`, `io.Writer`, files, and `bufio` with cleanup.

**Concept.** `io.Reader` and `io.Writer` are the core I/O interfaces. Files, buffers, and network connections implement them. `bufio` adds buffering and scanning. Opened files must be closed. Prefer streaming over reading an entire large file when the task allows.

**Example.**

```go
f, err := os.Open(path)
if err != nil {
    return err
}
defer f.Close()
_, err = io.Copy(os.Stdout, f)
return err
```

**Predict.** Does `io.Copy` need to know whether the source is a file or a buffer? No. Both can be readers.

**Debug.** Ignoring `Close` errors on a written file can hide a failed flush.

**Misconception.** `ioutil` helpers are historical. Current code uses `io` and `os`.

**Comparison.** Python file objects and Node streams are similar ideas. Go's small Reader/Writer interfaces are the composition point.

**Practical exercise.** Copy a file with `io.Copy`, then scan lines with `bufio.Scanner`. Close the file with `defer`. Predict what happens if `Close` is skipped on a write. Misconception: every I/O helper needs a custom interface.

**Assessment.** Demonstrate recall of io.Reader, io.Writer, files, and bufio; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

### `12.10.2` JSON, CSV, time, and configuration

**Learning objective.** Encode and decode JSON and CSV, parse time, and read configuration from the environment.

**Concept.** `encoding/json` uses exported fields and optional tags. `encoding/csv` reads records. `time` parses and formats with a reference layout. Configuration often starts from environment variables. Keep secrets out of source.

**Example.**

```go
type Item struct {
    Name string `json:"name"`
}
var item Item
err := json.Unmarshal(data, &item)
```

**Predict.** Does `json.Marshal` include an unexported field `name`? No.

**Debug.** Passing a non-pointer to `Unmarshal` fails. Pass `&item`.

**Misconception.** JSON numbers decoded into `any` become `float64` by default.

**Comparison.** Python `json` and PHP `json_decode` are similar. Go's static structs need tags and pointers.

**Practical exercise.** Decode a JSON object into a struct with tags, read a CSV row, and load `PORT` from the environment with a default. Predict the effect of an unexported field on JSON. Misconception: encoding/json writes unexported fields.

**Assessment.** Demonstrate recall of JSON, CSV, time, and configuration; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

### `12.10.3` Context, networking basics, and cleanup

**Learning objective.** Use `context` with I/O, make a simple network call, and clean up resources.

**Concept.** Network operations can block. Use timeouts and context. Close connections, response bodies, and files. `log/slog` can record structured events. Environment and flags configure the process. Cleanup belongs next to acquisition.

**Example.**

```go
ctx, cancel := context.WithTimeout(context.Background(), time.Second)
defer cancel()
d := net.Dialer{}
conn, err := d.DialContext(ctx, "tcp", addr)
```

**Predict.** If `DialContext` succeeds and the caller never closes `conn`, is the socket released immediately? No.

**Debug.** A missing timeout can hang a CLI forever on a bad network.

**Misconception.** Returning from a function does not close a connection unless `Close` or equivalent runs.

**Comparison.** Browser `fetch` hides some connection reuse. Go servers and clients must manage timeouts and close explicitly.

**Practical exercise.** Create a `net.Dialer` with timeout or a request context, then close the connection. Predict a leaked connection if `Close` is skipped. Misconception: the garbage collector closes sockets promptly enough for servers.

**Assessment.** Demonstrate recall of context, net basics, and resource cleanup; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

### `12.10.4` Streaming structured files

**Learning objective.** Build a CLI that streams structured files instead of loading everything first.

**Concept.** Streaming keeps memory bounded. `json.Decoder` can read a sequence of values. CSV readers yield records. Report the line or record number in errors. This is the practical application for the standard-library module.

**Example.**

```go
dec := json.NewDecoder(f)
for {
    var rec Record
    if err := dec.Decode(&rec); err == io.EOF {
        break
    } else if err != nil {
        return err
    }
}
```

**Predict.** Does `json.Decoder` require the whole file as one array? No. It can decode a stream of values.

**Debug.** A scanner token limit can fail on long lines. Check `scanner.Err()` after the loop.

**Misconception.** Successful loop exit is not enough; always check the terminal I/O error.

**Comparison.** Python can iterate a file object. Go uses readers, scanners, and decoders.

**Practical exercise.** Read a JSON lines or CSV file record by record, validate each record, and write a summary. Handle a malformed row with an error that names the line. Misconception: `os.ReadFile` is the right default for every file size.

**Assessment.** Demonstrate recall of streaming structured files; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

## `12.11` HTTP and Backend Engineering

### `12.11.1` Handlers, routing, and middleware

**Learning objective.** Write `net/http` handlers, route requests, and compose middleware.

**Concept.** Shared HTTP message concepts stay in `6.1`. This lesson teaches Go handlers: `ServeHTTP` or `func(http.ResponseWriter, *http.Request)`. `ServeMux` routes methods and paths. Middleware wraps a handler. Each request runs in its own goroutine in the standard server.

**Example.**

```go
mux := http.NewServeMux()
mux.HandleFunc("GET /health", func(w http.ResponseWriter, r *http.Request) {
    w.Write([]byte("ok"))
})
```

**Predict.** In current `ServeMux`, can a pattern include a method such as `GET /health`? Yes.

**Debug.** Writing a body without setting status still sends 200. Set error statuses explicitly.

**Misconception.** The standard library is enough for many APIs. A framework is optional.

**Comparison.** Python FastAPI and PHP frameworks add routing layers. Go's `net/http` already includes a server and mux.

**Practical exercise.** Serve `GET /health` with `http.ServeMux`, wrap logging middleware, and explain the request lifecycle. Predict which handler runs for an unmatched path. Misconception: a handler must use a third-party router to be valid Go.

**Assessment.** Demonstrate recall of HTTP handlers, routing, and middleware; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

### `12.11.2` JSON APIs, validation, and error responses

**Learning objective.** Build JSON endpoints that validate input and return structured errors.

**Concept.** Decode into a struct, validate, then write a status and JSON body. Use 4xx for client errors and 5xx for server failures. Do not leak internal error details. Shared REST design stays in `6.2`.

**Example.**

```go
if err := json.NewDecoder(r.Body).Decode(&in); err != nil {
    http.Error(w, "invalid json", http.StatusBadRequest)
    return
}
```

**Predict.** If decoding fails and the handler still writes 200, what does the client see? A success status with a confusing body.

**Debug.** Forgetting `Content-Type: application/json` makes some clients refuse to parse the body.

**Misconception.** Validation belongs at the HTTP boundary and again in the domain if invariants matter.

**Comparison.** FastAPI validates with types. Go handlers validate explicitly unless a library is added.

**Practical exercise.** Add `POST /items` that decodes JSON, rejects empty names, and returns 400 with a JSON error. Predict the status for invalid JSON. Misconception: returning 200 with an error string is a successful API.

**Assessment.** Demonstrate recall of JSON APIs, validation, and error responses; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

### `12.11.3` Clients, timeouts, and context propagation

**Learning objective.** Call HTTP services with timeouts, connection reuse, and request context.

**Concept.** The default client has no timeout. Set client or context timeouts. Reuse the client to reuse connections. Always close response bodies. Propagate the incoming request context to outbound calls so cancellation flows through.

**Example.**

```go
req, err := http.NewRequestWithContext(r.Context(), http.MethodGet, url, nil)
resp, err := client.Do(req)
defer resp.Body.Close()
```

**Predict.** If a handler ignores `r.Context()` and the client disconnects, does outbound work automatically stop? Not unless the code observes cancellation.

**Debug.** Failing to close `resp.Body` leaks connections and can stall reuse.

**Misconception.** A timeout on the server does not replace a timeout on the client.

**Comparison.** Python `requests` also needs timeouts. Go makes the missing timeout especially dangerous because the default is none.

**Practical exercise.** Create an `http.Client` with a timeout, send a request with context, and close the response body. Predict a hang if the default client has no timeout. Misconception: `http.Get` is safe for production without timeouts.

**Assessment.** Demonstrate recall of HTTP clients, timeouts, connection reuse, and context; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

### `12.11.4` Authentication, shutdown, versioning, and API tests

**Learning objective.** Add authentication checks, graceful shutdown, versioning, and handler tests to a REST API.

**Concept.** Authentication identifies the caller. Authorisation decides permission. Shared identity topics stay in `6.3` and `6.4`. This lesson applies them in Go middleware, adds graceful shutdown, a versioning choice, rate limiting as a boundary, and `httptest` coverage. Build a REST API using Go.

**Example.**

```go
srv := &http.Server{Addr: ":8080", Handler: mux}
go srv.ListenAndServe()
<-ctx.Done()
_ = srv.Shutdown(context.Background())
```

**Predict.** Does `ListenAndServe` return immediately on success? No. It blocks until the server stops.

**Debug.** Calling `Shutdown` without a timeout context can wait forever on stuck handlers.

**Misconception.** A valid token does not imply permission for every resource.

**Comparison.** The same auth ideas appear in PHP and Python services. Go expresses them as handler wrappers.

**Practical exercise.** Protect a route with a simple token check, shut down with `Server.Shutdown`, version a path or header, and test with `httptest`. Misconception: authentication and authorisation are the same check.

**Assessment.** Demonstrate recall of authentication, graceful shutdown, API versioning, and handler tests; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

## `12.12` Database Engineering

### `12.12.1` database/sql, drivers, and pooling

**Learning objective.** Open a PostgreSQL database with `database/sql`, a driver, and pool settings.

**Concept.** `database/sql` is the standard pool and query API. A driver such as `pgx` registers PostgreSQL. `sql.DB` is a pool, not one connection. Shared SQL stays in phase 3. This lesson teaches Go's handle, driver import, and pool limits.

**Example.**

```go
db, err := sql.Open("pgx", dsn)
db.SetMaxOpenConns(10)
err = db.PingContext(ctx)
```

**Predict.** Is `sql.DB` one TCP connection? No. It is a pool.

**Debug.** Forgetting the driver import leaves `sql.Open` unable to find the driver name.

**Misconception.** Creating a new `sql.DB` per request defeats pooling.

**Comparison.** Python and PHP ORMs hide pooling. Go services usually keep one process-wide pool.

**Practical exercise.** Open a pool with `sql.Open` and a PostgreSQL driver, `Ping` with context, and set max open connections. Predict whether `sql.Open` always connects immediately. Misconception: `sql.DB` is a single connection.

**Assessment.** Demonstrate recall of database/sql, drivers, and connection pooling; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

### `12.12.2` Parameterized queries, contexts, and cleanup

**Learning objective.** Run parameterized queries with context and close rows.

**Concept.** Always parameterize queries. Pass context so cancellation reaches the driver. `Query` returns rows that must be closed. `QueryRow` is for one row. Check `rows.Err` after iteration. Scan types must match columns.

**Example.**

```go
row := db.QueryRowContext(ctx, "SELECT name FROM users WHERE id = $1", id)
var name string
err := row.Scan(&name)
```

**Predict.** Is `fmt.Sprintf("SELECT ... %s", id)` safe for untrusted id? No.

**Debug.** Leaving rows open holds a pool connection and can exhaust the pool.

**Misconception.** Placeholders are driver-specific. PostgreSQL uses `$1`.

**Comparison.** The SQL injection rule is shared. Go's API makes parameters and cleanup explicit.

**Practical exercise.** Query a user by id with `$1`, scan into fields, and `defer rows.Close()`. Predict the risk of interpolating input into SQL. Misconception: `QueryRow` needs `rows.Close`.

**Assessment.** Demonstrate recall of parameterized queries, query contexts, and cleanup; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

### `12.12.3` Transactions and isolation

**Learning objective.** Run a transaction with commit, rollback, and an isolation awareness.

**Concept.** Shared transaction and isolation concepts stay in `3.9` and `3.10`. This lesson teaches `BeginTx`, `Commit`, and `Rollback` in Go. Defer rollback so a failed path does not leave the transaction open. Isolation is chosen on `TxOptions` when needed.

**Example.**

```go
tx, err := db.BeginTx(ctx, nil)
if err != nil {
    return err
}
defer tx.Rollback()
// exec statements
return tx.Commit()
```

**Predict.** If `Commit` succeeds, does the deferred `Rollback` undo the work? No. Rollback after commit is a no-op error that is usually ignored.

**Debug.** Returning after `BeginTx` without commit or rollback leaks a transaction connection.

**Misconception.** Autocommit statements are not a multi-statement transaction.

**Comparison.** The atomicity idea is the same as phase 3. Go requires explicit begin, commit, and rollback.

**Practical exercise.** Begin a transaction, update two rows, commit on success, and rollback on error with `defer`. Predict what happens if the function returns without commit or rollback. Misconception: a transaction is just two queries in a row.

**Assessment.** Demonstrate recall of database/sql transactions and isolation; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

### `12.12.4` Migrations, repositories, and integration tests

**Learning objective.** Apply migrations, hide SQL behind a repository, and integration-test persistence.

**Concept.** Migrations version schema changes. A repository keeps SQL at the persistence boundary. Integration tests prove queries, constraints, and transactions against a real database. Keep credentials in the environment. This is the practical application: extend the Go API with PostgreSQL.

**Example.**

```go
type UserRepo struct{ db *sql.DB }

func (r *UserRepo) ByID(ctx context.Context, id int64) (User, error)
```

**Predict.** If a migration is applied twice without a version table, what can happen? Duplicate or failing schema changes.

**Debug.** A repository that returns `sql.ErrNoRows` unchanged may be fine, or it may wrap a domain not-found error. Choose one contract.

**Misconception.** An in-memory fake cannot prove SQL syntax or constraint behaviour.

**Comparison.** Laravel and Python migration tools differ. The Go service still needs a repeatable schema path.

**Practical exercise.** Extend the Go API with a PostgreSQL repository, run migrations, and write an integration test against a disposable database. Misconception: unit tests with a fake store replace all database tests.

**Assessment.** Demonstrate recall of migrations, repositories, and integration testing; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

## `12.13` Testing and Debugging

### `12.13.1` Unit tests, tables, and subtests

**Learning objective.** Write unit tests with tables, subtests, and helpers.

**Concept.** The `testing` package is the standard unit-test tool. Files end in `_test.go`. Table-driven tests list cases. Subtests isolate cases. Helpers call `t.Helper`. Shared test strategy stays in `10.2`.

**Example.**

```go
func TestParseAge(t *testing.T) {
    tests := []struct{ in string; wantErr bool }{{"3", false}, {"x", true}}
    for _, tc := range tests {
        t.Run(tc.in, func(t *testing.T) {
            _, err := ParseAge(tc.in)
            if (err != nil) != tc.wantErr {
                t.Fatalf("err=%v", err)
            }
        })
    }
}
```

**Predict.** Does `go test` run `TestParseAge` in a file named `age.go`? No. Tests live in `_test.go` files.

**Debug.** A test that depends on map iteration order is flaky. Sort keys or compare maps with a helper.

**Misconception.** `t.Fatal` stops the current test function or subtest, not necessarily the whole package.

**Comparison.** pytest uses functions and fixtures. Go uses `TestXxx` and explicit setup.

**Practical exercise.** Table-test `ParseAge` with `t.Run`, mark helpers with `t.Helper`, and fail with a clear message. Predict whether a helper failure reports the helper line or the caller. Misconception: Go needs a third-party framework for unit tests.

**Assessment.** Demonstrate recall of unit tests, table-driven tests, subtests, and helpers; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

### `12.13.2` HTTP tests, doubles, and integration tests

**Learning objective.** Test handlers with `httptest`, substitute dependencies, and isolate integration tests.

**Concept.** `httptest` records handler responses without a live port, or starts a local server. Interfaces make fakes possible. Integration tests cover real I/O. Keep unit tests fast and deterministic.

**Example.**

```go
req := httptest.NewRequest(http.MethodGet, "/health", nil)
rec := httptest.NewRecorder()
mux.ServeHTTP(rec, req)
```

**Predict.** Does `NewRecorder` open a TCP port? No.

**Debug.** A handler that constructs its own database inside the function is hard to fake. Inject the dependency.

**Misconception.** A fake that always succeeds cannot prove error mapping.

**Comparison.** Python API tests often use a test client. Go uses `httptest` and injected interfaces.

**Practical exercise.** Use `httptest.NewRecorder` to test a handler, inject a fake store, and keep database tests behind a build tag or environment guard. Misconception: every test should hit the real network.

**Assessment.** Demonstrate recall of HTTP handler testing, test doubles, and integration tests; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

### `12.13.3` Fuzzing, benchmarks, race detector, and coverage

**Learning objective.** Add fuzz tests, benchmarks, race detection, and coverage measurement.

**Concept.** Fuzz tests feed generated input to find panics and invariant breaks. Benchmarks measure cost. The race detector instruments tests. Coverage shows which statements ran. None of these replaces assertions about behaviour.

**Example.**

```go
func FuzzParseAge(f *testing.F) {
    f.Add("12")
    f.Fuzz(func(t *testing.T, s string) {
        _, _ = ParseAge(s)
    })
}
```

**Predict.** If coverage is 100% and a test has no assertion, is the behaviour proven? No.

**Debug.** A benchmark that includes setup in the timed loop reports the wrong cost. Reset the timer or use `b.Loop`.

**Misconception.** Race-free tests are not the same as deadlock-free production traffic.

**Comparison.** Python coverage tools exist too. Go ships fuzzing, benchmarks, race, and coverage in the toolchain.

**Practical exercise.** Fuzz a parser, benchmark a hot function, run `go test -race`, and inspect coverage. Predict whether coverage proves correctness. Misconception: 100% coverage means the tests are sufficient.

**Assessment.** Demonstrate recall of fuzz testing, benchmarks, the race detector, and coverage; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

### `12.13.4` Debugging, static analysis, and concurrent tests

**Learning objective.** Debug failing tests, run `go vet`, and test concurrent code reproducibly.

**Concept.** Debug with failing tests, logs, and a debugger when needed. `go vet` and `go test` catch common mistakes; Go 1.27 `go test` also runs the `stdversion` vet check. Concurrent tests should wait on channels or WaitGroups, not arbitrary sleeps. Bound tests with timeouts.

**Example.**

```go
go test -timeout 10s -race ./...
```

**Predict.** If a test waits with `time.Sleep` for a goroutine, can a slow machine flake? Yes.

**Debug.** A hanging test often waits on a channel nobody closes. Add a timeout and inspect the wait.

**Misconception.** Static analysis finds some bugs. It does not replace tests.

**Comparison.** The same reproducibility rules apply in other languages. Go's race detector and timeouts are first-class.

**Practical exercise.** Reproduce a failing concurrent test, run `go vet`, and add a timeout so a deadlock fails instead of hanging. Misconception: adding sleep is a reliable way to wait for goroutines in tests.

**Assessment.** Demonstrate recall of debugging, static analysis, and concurrent code testing; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

## `12.14` Performance Engineering

### `12.14.1` Benchmark methodology

**Learning objective.** Write repeatable benchmarks and refuse to optimise without measurement.

**Concept.** Measure before changing code. Use `testing.B`, stable inputs, and repeated runs. Report allocations as well as time. Shared complexity reasoning stays in `2.1`. This lesson teaches Go benchmark practice.

**Example.**

```go
func BenchmarkParse(b *testing.B) {
    for b.Loop() {
        _, _ = ParseAge("42")
    }
}
```

**Predict.** If the benchmark prints inside the loop, is the result still a useful parse measurement? No.

**Debug.** Compiler elimination can remove unused results. Assign to a package-level sink if needed.

**Misconception.** Faster on one laptop run is not a proven improvement.

**Comparison.** The measurement rule is the same as roadmap Phase 2. Go provides benchmarks in `go test`.

**Practical exercise.** Benchmark two implementations, keep the input size fixed, and record ns/op and allocs. Predict the effect of including I/O setup in the loop. Misconception: a single timed run is a benchmark.

**Assessment.** Demonstrate recall of benchmark methodology; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

### `12.14.2` CPU, memory, pprof, and tracing

**Learning objective.** Profile CPU and memory with pprof and inspect execution traces.

**Concept.** pprof samples CPU and allocations. Traces show goroutine scheduling, syscalls, and GC. Profile a representative workload. `net/http/pprof` can expose profiles on a running server; protect that endpoint.

**Example.**

```go
go test -cpuprofile cpu.out -bench BenchmarkParse
go tool pprof cpu.out
```

**Predict.** Does a heap profile show currently live allocations or every allocation ever made, depending on the profile type? Heap profiles have in-use and alloc views; read the right one.

**Debug.** Profiling a debug build with extra logging can point at the logger, not the real hotspot.

**Misconception.** A flame graph is evidence, not a mandate to rewrite the first wide bar.

**Comparison.** Other languages have profilers too. Go ships pprof and trace with the toolchain.

**Practical exercise.** Capture a CPU profile and a heap profile for a slow path, then name the hottest function. Use `go tool trace` for scheduling clues. Misconception: a profile from a tiny input always matches production.

**Assessment.** Demonstrate recall of CPU profiling, memory profiling, pprof, and tracing; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

### `12.14.3` Contention, latency, and throughput

**Learning objective.** Relate lock contention, allocation, latency, and throughput.

**Concept.** Throughput is work per time. Latency is time per operation, including tails. Contention serialises goroutines. Extra concurrency can raise latency. GC and allocation affect tails. Measure the metric the user feels.

**Example.**

```go
// record p50 and p99, not only the mean
```

**Predict.** If a lock is held during a slow I/O call, what happens to other goroutines that need the lock? They wait.

**Debug.** Averages can hide a slow tail caused by GC or lock wait.

**Misconception.** CPU saturation and lock wait are different bottlenecks.

**Comparison.** Phase 2 performance work uses the same measurement habit. This lesson applies it to Go concurrency and allocation.

**Practical exercise.** Measure a mutex-protected counter under concurrency, then compare with sharding or atomics. Record latency and throughput, not only average time. Misconception: more goroutines always increase throughput.

**Assessment.** Demonstrate recall of lock contention, latency, and throughput; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

### `12.14.4` Measure-first optimisation

**Learning objective.** Improve a measured hotspot and prove the change with a repeatable comparison.

**Concept.** Optimise the measured path. Keep correctness tests green. Watch for performance regressions in benchmarks. Prefer simpler code unless the numbers justify complexity. Document the trade-off.

**Example.**

```go
// 1. benchmark  2. profile  3. change one thing  4. benchmark again
```

**Predict.** If the second benchmark is faster but tests fail, is the optimisation acceptable? No.

**Debug.** Changing three things at once makes the cause of a speedup unknown.

**Misconception.** Micro-optimising a cold path rarely moves service latency.

**Comparison.** The same discipline applies to Python and PHP services. Go just makes allocation and contention easier to see.

**Practical exercise.** Profile the Go API or CLI, change one hotspot, and show before-and-after numbers. Keep a note of the trade-off. Misconception: rewriting in a clever style is optimisation.

**Assessment.** Demonstrate recall of measure-first optimisation and trade-offs; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

## `12.15` Production and Cloud-Native Go

### `12.15.1` Configuration, slog, health, and shutdown

**Learning objective.** Configure a service from the environment, log with `slog`, and expose health and readiness.

**Concept.** Production processes read config from the environment, log structured events, and distinguish live from ready. Readiness can fail while a dependency is down. Shutdown stops new work and waits for in-flight requests. Shared observability ideas stay in `10.4`.

**Example.**

```go
logger := slog.New(slog.NewJSONHandler(os.Stdout, nil))
slog.SetDefault(logger)
```

**Predict.** If the database is down, should readiness still return success? No. Liveness may still succeed if the process is running.

**Debug.** Logging secrets in config dumps is an incident. Redact tokens and passwords.

**Misconception.** A health check that always returns 200 hides a broken dependency.

**Comparison.** Python production services use the same health split. Go uses `slog` and `Server.Shutdown`.

**Practical exercise.** Load config from environment variables, log JSON with `slog`, add `/healthz` and `/readyz`, and shut down on signal. Misconception: liveness and readiness are the same check.

**Assessment.** Demonstrate recall of configuration, structured logging, health, readiness, and shutdown; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

### `12.15.2` Metrics, tracing, and OpenTelemetry

**Learning objective.** Emit metrics and traces, including OpenTelemetry concepts, without coupling handlers to one vendor.

**Concept.** Metrics aggregate. Traces follow one request. OpenTelemetry is a vendor-neutral instrumentation standard. Propagate context. Keep instrumentation at boundaries. This lesson may use the OpenTelemetry Go libraries when the standard library is not enough; do not add them until the learning objective needs them.

**Example.**

```go
// start a span from the request context, end it on return
```

**Predict.** If two services do not propagate trace context, can one trace show both hops? No.

**Debug.** High-cardinality metric labels such as raw user IDs can explode storage.

**Misconception.** A trace is not a substitute for a metric, and a metric is not a substitute for a log.

**Comparison.** The observability model is shared with `10.4`. Go services export it through handlers, clients, and context.

**Practical exercise.** Add a request counter and a trace span around a handler or repository call. Explain what a trace ID is for. Misconception: logs alone are enough to follow one request across services.

**Assessment.** Demonstrate recall of metrics, distributed tracing, and OpenTelemetry; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

### `12.15.3` Docker, CI, secrets, TLS, and vulnerability checks

**Learning objective.** Containerise a Go service with a multi-stage build and handle secrets, TLS, CI, and vulnerability checks.

**Concept.** Multi-stage builds compile in one image and copy the binary into a small runtime image. CI runs tests and scans. Secrets come from the environment or a secret store. TLS protects HTTP in transit. Shared Docker and CI topics stay in phase 8 and `10.3`.

**Example.**

```go
FROM golang:1.27 AS build
WORKDIR /src
COPY . .
RUN go test ./... && go build -o /out/api .

FROM gcr.io/distroless/base-debian12
COPY --from=build /out/api /api
```

**Predict.** If the runtime image still contains the compiler and source, is that required to run the binary? No.

**Debug.** Copying `.env` into the image leaks secrets to anyone who can pull it.

**Misconception.** TLS on the public edge does not automatically encrypt every internal hop.

**Comparison.** The container model is the same as phase 8. Go's static binary makes small runtime images practical.

**Practical exercise.** Write a multi-stage Dockerfile, run tests in CI, keep secrets out of the image, and explain TLS termination. Run `govulncheck` or an equivalent scan. Misconception: a container image is a safe place to bake credentials.

**Assessment.** Demonstrate recall of Docker, CI, secrets, TLS, and dependency vulnerability checks; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

### `12.15.4` Azure containers and operational troubleshooting

**Learning objective.** Prepare the Go API for Azure container deployment and troubleshoot a failed revision.

**Concept.** Cloud deployment runs the same container with platform probes, identity, and secrets. Shared Azure topics stay in phase 8. This lesson applies them to a Go service: listen on the expected port, read config, fail clearly, and use logs to diagnose a bad revision.

**Example.**

```go
// process reads PORT and DATABASE_URL; missing DATABASE_URL exits non-zero with a log
```

**Predict.** If the app listens on 8080 and the platform sends traffic to another port, do requests arrive? No.

**Debug.** A crash loop with no logs often means the process never started or logs went to a file instead of stdout.

**Misconception.** Cloud hosting does not remove the need for timeouts, health checks, and migrations.

**Comparison.** The platform concepts stay in Azure lessons. This lesson is the Go service's operational contract.

**Practical exercise.** Describe how the container would run on Azure Container Apps, which settings are secrets, and how logs and probes are checked. Walk a failed start caused by a missing `DATABASE_URL`. Misconception: a successful local `go run` proves the cloud revision is healthy.

**Assessment.** Demonstrate recall of Azure container deployment concepts and operational troubleshooting; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

## `12.16` Advanced Go and Capstones

### `12.16.1` Advanced packages, APIs, and libraries

**Learning objective.** Design a maintainable library API with compatibility and dependency discipline.

**Concept.** Advanced package design keeps the public surface small, documents errors, and avoids unnecessary dependencies. Compatibility is a promise to importers. At scale, module versions and replace directives need discipline. Prefer the standard library when it meets the objective.

**Example.**

```go
// exported: Open, Close, ErrNotFound
// unexported: parseHeader, defaultTimeout
```

**Predict.** If a minor release renames an exported function, is that compatible? No.

**Debug.** A library that panics on ordinary bad input forces every caller into recover.

**Misconception.** Internal convenience is not a reason to export a name.

**Comparison.** The same API discipline applies to Python packages. Go makes export mechanically visible.

**Practical exercise.** Review the capstone packages for exported surface, error contracts, and versioning. Remove one leaked internal type. Misconception: a library should export every helper used internally.

**Assessment.** Demonstrate recall of advanced package design, API compatibility, and library maintenance; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

### `12.16.2` Advanced concurrency and runtime trade-offs

**Learning objective.** Choose concurrency patterns with runtime, reflection, and generics trade-offs in mind.

**Concept.** Sometimes one goroutine owns state and others send commands. Sometimes a mutex is clearer. Runtime knowledge helps diagnosis, but production services should not depend on undocumented scheduler details. Reflection and generics have costs in complexity. Choose the pattern the team can test.

**Example.**

```go
// owner loop: for { select { case op := <-ops: ...; case <-ctx.Done(): return } }
```

**Predict.** If every caller mutates a shared map under no lock and no owner, is the cache safe? No.

**Debug.** A pipeline that never closes or cancels looks healthy until goroutine counts climb.

**Misconception.** Using more concurrency primitives does not make a design more correct.

**Comparison.** Python asyncio tasks and Go goroutines both need lifecycle control. Go also has parallel memory sharing.

**Practical exercise.** Compare a mutex-protected map with a single owner goroutine for a shared cache. Explain when reflection or a generic helper is justified. Misconception: channels are always simpler than mutexes.

**Assessment.** Demonstrate recall of advanced concurrency, runtime trade-offs, reflection, and generics; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

### `12.16.3` Capstones A and B: CLI processing and REST with PostgreSQL

**Learning objective.** Complete a CLI data-processing capstone and a REST API with PostgreSQL.

**Concept.** Capstones increase complexity gradually. A is a command-line data processor. B adds HTTP and PostgreSQL. Both need explicit errors, tests, and a README of how to run. Do not skip earlier backend lessons; these capstones apply them.

**Example.**

```go
// A: parse flags, stream input, write summary
// B: handlers -> service -> repository -> PostgreSQL
```

**Predict.** If capstone B stores SQL in every handler, is the service boundary clear? No.

**Debug.** A capstone that works only with one hardcoded file path is not finished.

**Misconception.** Passing a happy-path demo is not the same as handling invalid input and failed queries.

**Comparison.** Earlier Python FastAPI work is a parallel backend path. This capstone is the Go application of the same engineering habits.

**Practical exercise.** Capstone A: a CLI that streams structured files, validates records, and reports errors. Capstone B: a REST API with PostgreSQL persistence, migrations, and tests. Misconception: a capstone is complete when it compiles once.

**Assessment.** Demonstrate recall of capstones A and B; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.

### `12.16.4` Capstones C to E: workers, observability, and a distributed component

**Learning objective.** Complete concurrent, containerised, and distributed capstones with cancellation and observability.

**Concept.** C applies concurrency, cancellation, retries with limits, and shutdown. D applies containers and observability. E integrates with another service and respects service boundaries. Shared distributed-systems ideas stay in `7.3` and `7.6`. Advanced runtime knowledge is useful here, after practical backend work, not before it.

**Example.**

```go
// C: workers + context + bounded retry + Shutdown
// D: Docker + /readyz + slog
// E: client timeout + context + mapped errors
```

**Predict.** If capstone E retries forever on a 400 response, is that a useful retry? No. Retry transient failures, not permanent client errors.

**Debug.** A worker that ignores cancel during a retry sleep delays shutdown.

**Misconception.** A distributed call without a timeout can stall the whole worker pool.

**Comparison.** The integration problem is shared with backend and system design. This capstone is the Go implementation.

**Practical exercise.** Capstone C: a worker service with cancellation, retries, and graceful shutdown. Capstone D: containerise the service with health checks and structured logs. Capstone E: integrate one Go component with another service over HTTP, with timeouts and context. Misconception: retries without bounds are reliability.

**Assessment.** Demonstrate recall of capstones C, D, and E; explain why it behaves that way; complete the practical exercise with only light prompting. Score recall, technical reasoning, and practical application only when tested. No scores are assigned in this proposal.
