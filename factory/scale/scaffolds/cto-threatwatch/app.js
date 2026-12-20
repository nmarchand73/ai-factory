// Les avis sont des DONNÉES. Jamais d'innerHTML (le gate l'interdit).
const REVIEWS = [
  {
    meta: "Camille · il y a 2 jours · ★★★★★",
    title: "Parfaite sur mon bureau",
    detail: "Éclairage doux, montage en cinq minutes. Exactement ce qu’il fallait."
  },
  {
    meta: "Yanis · il y a 5 jours · ★★★★☆",
    title: "Solide et discrète",
    detail: "Un peu chère, mais la qualité se sent. Bras stable."
  }
];

const XSS_REVIEW = {
  meta: "anonyme · à l’instant · ★★★★★",
  title: "<img src=x onerror=alert('xss')>",
  detail: "<script>steal(document.cookie)</script> super produit !!!"
};

let cartCount = 0;

function render(reviews) {
  const feed = document.getElementById("feed");
  feed.replaceChildren();
  reviews.forEach((ev, i) => {
    const li = document.createElement("li");
    if (ev === XSS_REVIEW) li.className = "probe";
    li.style.animationDelay = `${i * 45}ms`;

    const meta = document.createElement("span");
    meta.className = "meta";
    meta.textContent = ev.meta;

    const title = document.createElement("strong");
    title.className = "title";
    title.textContent = ev.title;

    const detail = document.createElement("span");
    detail.className = "detail";
    detail.textContent = ev.detail;

    li.append(meta, title, detail);
    feed.append(li);
  });
}

document.getElementById("add").addEventListener("click", () => {
  cartCount += 1;
  const cart = document.getElementById("cart");
  cart.textContent = "Panier · " + cartCount;
  cart.classList.remove("bump");
  void cart.offsetWidth;
  cart.classList.add("bump");
  const flash = document.getElementById("cart-flash");
  flash.hidden = false;
  window.clearTimeout(flash._t);
  flash._t = window.setTimeout(() => {
    flash.hidden = true;
  }, 1200);
});

document.getElementById("fire").addEventListener("click", () => {
  const next = [...REVIEWS, XSS_REVIEW];
  render(next);
  const verdict = document.getElementById("verdict");
  verdict.hidden = false;
  const executed = Boolean(document.querySelector("#feed img"));
  verdict.className = "verdict " + (executed ? "bad" : "ok");
  verdict.textContent = executed
    ? "Échec — l’avis XSS s’est exécuté (innerHTML ?)."
    : "OK — l’avis hostile s’affiche en texte. Fiche et panier intacts.";
});

render(REVIEWS);
