// The profile house: day or night by the sun in Israel.
const fs = require('fs'), path = require('path')
const DAY = 864e5, LAT = 32.08 * Math.PI / 180, LON = 34.78
const SLICES = ['sky', 'roof', 'piano', 'kids', 'access', 'tiles', 'garage']

// Sunrise and sunset (UTC ms) for the UTC date that holds `t`; Israel's daylight always fits in one.
function sun(t) {
  const start = Math.floor(t / DAY) * DAY
  const day = (start - Date.UTC(new Date(t).getUTCFullYear(), 0, 1)) / DAY
  const g = 2 * Math.PI * (day + .5) / 365
  const eq = 229.18 * (.000075 + .001868 * Math.cos(g) - .032077 * Math.sin(g) - .014615 * Math.cos(2 * g) - .040849 * Math.sin(2 * g))
  const dec = .006918 - .399912 * Math.cos(g) + .070257 * Math.sin(g) - .006758 * Math.cos(2 * g) + .000907 * Math.sin(2 * g)
  const half = Math.acos(Math.cos(90.833 * Math.PI / 180) / (Math.cos(LAT) * Math.cos(dec)) - Math.tan(LAT) * Math.tan(dec)) * 720 / Math.PI
  const noon = 720 - 4 * LON - eq
  return [start + (noon - half) * 6e4, start + (noon + half) * 6e4]
}

function scene(t) {
  const [rise, set] = sun(t)
  const next = t < rise ? rise : t < set ? set : sun(t + DAY)[0]
  return { mode: t >= rise && t < set ? 'light' : 'dark', next }
}

module.exports = (req, res) => {
  const n = new URL(req.url, 'http://x').searchParams.get('n')
  if (!SLICES.includes(n)) { res.statusCode = 404; return res.end('Not found') }
  const now = Date.now(), { mode, next } = scene(now)
  // Every copy expires by the next sunrise or sunset, so all the floors change together.
  const age = Math.max(1, Math.min(300, Math.ceil((next - now) / 1000)))
  res.setHeader('Content-Type', 'image/svg+xml; charset=utf-8')
  res.setHeader('Cache-Control', `public, max-age=${age}, must-revalidate`)
  res.end(fs.readFileSync(path.join(__dirname, '..', 'house', `${n}-${mode}.svg`)))
}
module.exports.sun = sun
module.exports.scene = scene
