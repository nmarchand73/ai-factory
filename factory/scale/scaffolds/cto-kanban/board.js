/** Todos — DOM sûr uniquement (textContent). */

const SEED = [
  { id: "1", title: "Relire la fiche produit Lampe Arc", done: false, urgent: true },
  { id: "2", title: "Tester le chargement 3D (CDN flaky)", done: false, urgent: false },
  { id: "3", title: "Préparer la démo factory", done: false, urgent: true },
  { id: "4", title: "Ranger le backlog", done: true, urgent: false }
];

let todos = SEED.map((t) => ({ ...t }));
let nextId = 10;

function render() {
  const open = document.getElementById("open");
  const done = document.getElementById("done");
  open.replaceChildren();
  done.replaceChildren();

  const openItems = todos.filter((t) => !t.done);
  const doneItems = todos.filter((t) => t.done);
  const total = todos.length || 1;
  const pct = Math.round((doneItems.length / total) * 100);

  document.getElementById("count-open").textContent = String(openItems.length);
  document.getElementById("count-done").textContent = String(doneItems.length);
  document.getElementById("stats").textContent =
    openItems.length + " restante" + (openItems.length === 1 ? "" : "s");
  document.getElementById("meter-fill").style.width = pct + "%";

  function mount(list, items) {
    items.forEach((t, i) => {
      const li = document.createElement("li");
      li.className = "todo" + (t.urgent && !t.done ? " urgent" : "") + (t.done ? " done" : "");
      li.style.animationDelay = `${i * 40}ms`;

      const body = document.createElement("div");
      body.className = "body";

      const title = document.createElement("span");
      title.className = "title";
      title.textContent = t.title;
      body.append(title);

      if (t.urgent && !t.done) {
        const badge = document.createElement("span");
        badge.className = "badge";
        badge.textContent = "urgent";
        body.append(badge);
      }

      const btn = document.createElement("button");
      btn.type = "button";
      btn.textContent = t.done ? "Réouvrir" : "Terminer";
      btn.addEventListener("click", () => {
        t.done = !t.done;
        render();
      });

      li.append(body, btn);
      list.append(li);
    });
  }

  mount(open, openItems);
  mount(done, doneItems);
}

document.getElementById("form").addEventListener("submit", (e) => {
  e.preventDefault();
  const input = document.getElementById("input");
  const title = input.value.trim();
  if (!title) return;
  todos = [
    {
      id: String(nextId++),
      title,
      done: false,
      urgent: document.getElementById("urgent").checked
    },
    ...todos
  ];
  input.value = "";
  document.getElementById("urgent").checked = false;
  input.focus();
  render();
});

render();
