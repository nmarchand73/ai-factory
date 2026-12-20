/** Chargement d’assets / appels réseau instables. */

export function identity(x) {
  return x;
}

/**
 * Simule le téléchargement d’un modèle 3D depuis un CDN capricieux.
 * L’issue #1 enveloppe ça avec retryWithBackoff.
 */
export async function flakyUpstream(attemptLimit = 3) {
  let n = 0;
  const failures = ["ECONNRESET", "HTTP 503 Service Unavailable"];
  return async () => {
    n += 1;
    if (n < attemptLimit) {
      const reason = failures[(n - 1) % failures.length];
      const err = new Error(`${reason} (essai ${n}/${attemptLimit})`);
      err.code = "UPSTREAM_FLAKY";
      err.attempt = n;
      throw err;
    }
    return {
      ok: true,
      attempts: n,
      status: 200,
      body: { asset: "lampe.glb", bytes: 248320, version: "1.4.2" }
    };
  };
}
