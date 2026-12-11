/* KD MEU VEREADOR — Service Worker mínimo (offline: leitura dos dados já carregados).
   Cacheia a página e os arquivos de dados. Não coleta nem envia dados. */
const CACHE = 'kd-meu-vereador-v6';
const ARQUIVOS = ['index.html', 'manifest.webmanifest', 'data/vereadores.json', 'data/materias-resumo.json', 'data/sync-log.json', 'data/votos-por-bairro-2024.json', 'data/leis-sancionadas-2025-2026.json'];
self.addEventListener('install', (e) => {
  e.waitUntil(caches.open(CACHE).then((c) => c.addAll(ARQUIVOS)).catch(() => {}));
  self.skipWaiting();
});
self.addEventListener('activate', (e) => {
  e.waitUntil(caches.keys().then((ks) => Promise.all(ks.filter((k) => k !== CACHE).map((k) => caches.delete(k)))));
  self.clients.claim();
});
self.addEventListener('fetch', (e) => {
  if (e.request.method !== 'GET') return;
  e.respondWith(
    caches.match(e.request).then((r) => r || fetch(e.request).then((resp) => {
      const copia = resp.clone();
      caches.open(CACHE).then((c) => c.put(e.request, copia)).catch(() => {});
      return resp;
    }).catch(() => caches.match('index.html')))
  );
});
