// Builds parchment-map vector paths (land + borders) and city pixel positions -> napoleon/lib/maps.json
import fs from "fs";
import { geoMercator, geoPath } from "d3-geo";
import { feature, mesh } from "topojson-client";
const topo = JSON.parse(fs.readFileSync("node_modules/world-atlas/countries-50m.json"));
const land = feature(topo, topo.objects.land);
const borders = mesh(topo, topo.objects.countries, (a, b) => a !== b);
const W = 1920, H = 1080;
const regions = {
  med:    { box: [-9, 29, 38, 50.5], pts: { Ajaccio:[8.74,41.92], Toulon:[5.93,43.12], Alexandria:[29.92,31.2], Aboukir:[30.06,31.33], Cairo:[31.24,30.04], Paris:[2.35,48.85], Malta:[14.5,35.9], Elba:[10.3,42.77], Cannes:[7.0,43.55] } },
  italy:  { box: [5.5, 42.2, 15.2, 47.2], pts: { Nice:[7.26,43.7], Montenotte:[8.35,44.38], Lodi:[9.5,45.31], Arcole:[11.28,45.35], Rivoli:[10.79,45.57], Mantua:[10.79,45.16], CampoFormio:[13.0,45.95], Milan:[9.19,45.46] } },
  carib:  { box: [-82, 11, -52, 26], pts: { SaintDomingue:[-72.6,19.0], Guadeloupe:[-61.55,16.25], Martinique:[-61.0,14.65], Brest:[-4.5,48.4] } },
  russia: { box: [10, 44, 46, 60], pts: { Niemen:[24.0,54.9], Vilna:[25.3,54.7], Smolensk:[32.05,54.78], Borodino:[35.82,55.52], Moscow:[37.62,55.75], Berezina:[28.3,54.3], Kaunas:[23.9,54.9] } },
};
const out = {};
for (const [k, r] of Object.entries(regions)) {
  const [x0, y0, x1, y1] = r.box;
  const pad = 0;
  const proj = geoMercator().fitExtent([[pad, pad], [W - pad, H - pad]],
    { type: "MultiPoint", coordinates: [[x0,y0],[x1,y1]] }).clipExtent([[-40,-40],[W+40,H+40]]);
  const path = geoPath(proj).digits(1);
  const pts = {};
  for (const [n, ll] of Object.entries(r.pts)) { const p = proj(ll); pts[n] = [Math.round(p[0]), Math.round(p[1])]; }
  out[k] = { land: path(land), borders: path(borders), pts };
}
fs.writeFileSync("napoleon/lib/maps.json", JSON.stringify(out));
for (const k in out) console.log(k, out[k].land.length, out[k].borders.length, JSON.stringify(out[k].pts).slice(0,90));
