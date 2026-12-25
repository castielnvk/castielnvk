// land.json / az.json -> dots.json (globe dot grid)
const fs = require('fs');
const land = JSON.parse(fs.readFileSync('land.json')), az = JSON.parse(fs.readFileSync('az.json'));
const polys = g => (g.type === 'Polygon' ? [g.coordinates] : g.coordinates);
function inRing(x, y, r) { let c = false; for (let i = 0, j = r.length - 1; i < r.length; j = i++) { const [xi, yi] = r[i], [xj, yj] = r[j]; if ((yi > y) !== (yj > y) && x < (xj - xi) * (y - yi) / (yj - yi) + xi) c = !c; } return c; }
const inside = (geom, x, y) => polys(geom).some(p => inRing(x, y, p[0]) && !p.slice(1).some(h => inRing(x, y, h)));
const L = land.features[0].geometry, A = az.geometry;
const pts = [];
for (let lat = -58; lat <= 80; lat += 1.6) { const st = 1.6 / Math.cos(lat * Math.PI / 180); for (let lon = -180; lon < 180; lon += st) if (inside(L, lon, lat)) pts.push([+lon.toFixed(2), +lat.toFixed(2)]); }
const azp = [];
for (let lat = 38.3; lat <= 41.95; lat += .16) for (let lon = 44.7; lon <= 50.7; lon += .2) if (inside(A, lon, lat)) azp.push([+lon.toFixed(2), +lat.toFixed(2)]);
fs.writeFileSync('dots.json', JSON.stringify({ land: pts, az: azp }));
console.log(pts.length, azp.length);
