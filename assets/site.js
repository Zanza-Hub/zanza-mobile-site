'use strict';
for (const el of document.querySelectorAll('[data-year]')) el.textContent = String(new Date().getFullYear());
const config = window.ZANZA_LINKS || {};
function validUrl(value) {
  try { const url = new URL(value); return url.protocol === 'https:' && !url.username && !url.password ? url.href : null; }
  catch { return null; }
}
const container = document.getElementById('access-links');
if (container) {
  const platforms = ['android', 'web'];
  platforms.forEach((key, index) => {
    const data = config[key]; const url = validUrl(data?.url);
    if (!url) return;
    const row = container.children[index];
    row.querySelector('small').textContent = data.detail || 'Disponível no canal oficial';
    const link = document.createElement('a'); link.href = url; link.className = 'platform-action';
    link.textContent = data.label || (key === 'android' ? 'Baixar' : 'Abrir');
    row.querySelector('.pending').replaceWith(link);
  });
}
