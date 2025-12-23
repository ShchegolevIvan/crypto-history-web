const API_URL = "http://127.0.0.1:8000/api/transform";

const elAlg = document.getElementById("algorithm");
const elMode = document.getElementById("mode");
const elKey = document.getElementById("key");
const elInput = document.getElementById("input");
const elOutput = document.getElementById("output");
const elHint = document.getElementById("hint");
const elExamples = document.getElementById("examples");

const examples = {
  ex1: "ааа ббб аабб аааб ббаа",
  ex2: "ABCDEFGHIJKLMNOPQRSTUVWXYZ",
  ex3: "Привет, World! 2025-12-23: test TEST, ёжик ЁЖИК.",
  ex4: "Съешь ещё этих мягких французских булок, да выпей чаю. The quick brown fox jumps over the lazy dog."
};

function setHint(msg = "") { elHint.textContent = msg; }

function updateKeyPlaceholder() {
  if (elAlg.value === "gronsfeld") {
    elKey.placeholder = "Только цифры, напр. 314159";
    setHint("Гронсфельд: ключ = цифры. Индекс ключа двигается только на буквах.");
  } else {
    elKey.placeholder = "Слово без пробелов, напр. ZEBRA";
    setHint("Табличная: ключевое слово задаёт порядок чтения столбцов.");
  }
}

elAlg.addEventListener("change", updateKeyPlaceholder);
updateKeyPlaceholder();

document.getElementById("run").addEventListener("click", async () => {
  setHint("");
  try {
    const payload = {
      algorithm: elAlg.value,
      mode: elMode.value,
      key: elKey.value,
      text: elInput.value
    };

    const r = await fetch(API_URL, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload)
    });

    if (!r.ok) {
      const txt = await r.text();
      throw new Error(txt || `HTTP ${r.status}`);
    }

    const data = await r.json();
    elOutput.value = data.result ?? "";
  } catch (e) {
    setHint("Ошибка: " + (e.message || e));
  }
});

document.getElementById("swap").addEventListener("click", () => {
  const tmp = elInput.value;
  elInput.value = elOutput.value;
  elOutput.value = tmp;
});

document.getElementById("clear").addEventListener("click", () => {
  elInput.value = "";
  elOutput.value = "";
  setHint("");
});

elExamples.addEventListener("change", () => {
  const key = elExamples.value;
  if (!key) return;
  elInput.value = examples[key];
  elExamples.value = "";
});

document.getElementById("copy").addEventListener("click", async () => {
  try {
    await navigator.clipboard.writeText(elOutput.value);
    setHint("Скопировано в буфер обмена.");
  } catch {
    setHint("Не удалось скопировать (права браузера).");
  }
});

document.getElementById("download").addEventListener("click", () => {
  const blob = new Blob([elOutput.value], { type: "text/plain;charset=utf-8" });
  const url = URL.createObjectURL(blob);
  const a = document.createElement("a");
  a.href = url;
  a.download = "result.txt";
  document.body.appendChild(a);
  a.click();
  a.remove();
  URL.revokeObjectURL(url);
});
