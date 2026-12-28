<a id="the-kernel-boundary"></a>

# Межа ядра

`crates/kernel` — це межа B-rep ядра SolidCraft. Ядром моделювання, що стоїть за нею, є `solidcore` — вендорний порт SMLib від NVIDIA на Rust (`solidcore/`): `crates/smlib` обгортає його в безпечний API, а `crates/kernel` перетворює це на операції, які використовує застосунок. Код, що викликає ці функції, отримує типи SolidCraft (`Body`, індекси граней та ребер, сітки, вимірювання) та `KernelError` замість типів ядра і панік.

## `guard`

Вендорне ядро може панікувати на геометрії, яку воно не може обробити. Кожен виклик до нього проходить через `solidcraft_kernel::guard`, який перехоплює паніку та перетворює її на `KernelError::Internal`, залишаючи модель без змін:

```rust
pub fn guard<T>(what: &str, f: impl FnOnce() -> Result<T>) -> Result<T>
```

Невдалий елемент побудови показує помилку на стрічці історії; він ніколи не призводить до аварійного завершення застосунку.

<a id="what-is-our-own"></a>

## Наш власний код

Операції B-rep належать `solidcore`. Власний код SolidCraft у `crates/kernel` — це межа навколо нього: публічний API, сітки для відображення, вимірювання, постійні імена та обмін даними у форматі STEP. Невдала операція ядра залишатиметься такою, доки ядро не буде виправлено; на боці SolidCraft немає обхідних шляхів (`tests/kernel-cases/README.md`).

<a id="the-vendored-kernel"></a>

## Вендорне ядро

`solidcore` додано як вендорну залежність у каталог `solidcore/` за допомогою `git subtree` і збирається звідти як шляхові залежності `solidcore` та `solidcore-record`. Розробляйте його там, у звичайних комітах; `.github/workflows/solidcore-mirror.yml` віддзеркалює внесені туди зміни назад у [tangency-labs/solidcore](https://github.com/tangency-labs/solidcore). `solidcore/` та `vendor/` виключені з наших правил fmt та clippy, оскільки це не наш код.
