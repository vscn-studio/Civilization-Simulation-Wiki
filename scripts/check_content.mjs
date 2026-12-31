import fs from 'node:fs'
import path from 'node:path'
import assert from 'node:assert/strict'
import { createHash } from 'node:crypto'
import { nav, sidebar } from '../docs/.vitepress/navigation.mjs'
import { expandCatalogue } from '../docs/.vitepress/theme/nutrition.mjs'
const read = p => fs.readFileSync(p,'utf8')
const resolvePage = link => {
  const raw=link.split('#')[0].replace(/^\//,'')
  return fs.existsSync('docs/'+raw+'.md') ? 'docs/'+raw+'.md' : 'docs/'+raw+(raw.endsWith('/')?'':'/')+'index.md'
}
for (const i of [...nav,...Object.values(sidebar).flatMap(groups=>groups.flatMap(g=>g.items))]) assert(fs.existsSync(resolvePage(i.link)),i.link)
for (const id of ['vsscsmod','vsscpmod','vsslssmod']) {
  assert(!read('docs/mods/entries/'+id+'.md').includes('| SHA-256 前 12 位 |'))
  assert(!fs.existsSync('docs/develop/sources/'+id+'.md'))
}
const data=JSON.parse(read('docs/public/data/food-catalogue.json'))
assert(data.foods.length>=350)
assert.equal(data.calibrations.length,414)
assert(!('patches' in data))
assert(data.foods.every(f=>!('file' in f)))
assert(data.calibrations.every(c=>!('Source' in c) && !('PortionBasis' in c)))
assert.equal(data.calibrationNames.length,data.calibrations.length)
assert.equal(data.foods.length,data.counts.foodRows)
assert(data.calibrationNames.some(n=>n.some(s=>s.includes('胡萝卜'))))
const nutrition=JSON.parse(read('docs/public/data/nutrition-catalogue.json'))
const foods=expandCatalogue(nutrition)
assert.equal(foods.length,nutrition.counts.records)
assert.equal(nutrition.rows.length,nutrition.counts.items)
assert.equal(nutrition.pieVariants.length,nutrition.counts.pies)
assert.equal(new Set(foods.map(r=>r.id)).size,foods.length)
assert(foods.length>9000 && nutrition.rows.length>400)
assert.equal(nutrition.coverage.unresolvedVariants.length,0)
assert(foods.every(r=>r.dose.mass>0 && Object.values(r.dose.values).every(v=>Number.isFinite(v)&&v>=0)))
assert(nutrition.mealRecipes.some(r=>r.code==='game:porridge'))
const mods=JSON.parse(read('docs/public/data/mod-catalogue.json'))
assert.equal(mods.length,JSON.parse(read('scripts/inventory-manifest.json')).length)
assert(mods.every(m=>m.title && m.category!=='待分类的新模组'))
assert.equal(new Set(mods.map(m=>m.id)).size,mods.length)
assert(mods.every(m=>Object.keys(m).sort().join(',')==='category,id,name,slug,title,version'))
const currentGuides = {
  vsscsmod: ['guide/civilization','admin/civilization-config'],
  vsscpmod: ['guide/patches'],
  vsslssmod: ['guide/survival','guide/survival-source','guide/handbook','develop/api']
}
for (const [slug, guides] of Object.entries(currentGuides)) {
  const version = mods.find(m=>m.slug===slug).version
  for (const file of ['guide/start', ...guides]) {
    assert(read('docs/'+file+'.md').includes(version), file+' missing '+slug+' '+version)
  }
}
assert(read('docs/develop/api.md').includes('RegisterFoodV1'))
const commandBook=JSON.parse(read('scripts/mod-commands.json'))
const settings=JSON.parse(read('scripts/pack-settings.json'))
const entriesIndex=read('docs/admin/commands-full.md')
const settingsIndex=read('docs/admin/modconfig-inventory.md')
const slugs=mods.map(m=>m.slug).sort()
const pages=dir=>fs.readdirSync(dir).filter(n=>n.endsWith('.md')).map(n=>n.slice(0,-3)).sort()
assert.deepEqual(pages('docs/mods/entries'),slugs)
assert.deepEqual(Object.keys(settings).sort(),slugs)
const selfDeveloped = read('docs/core/index.md')
for (const id of ['vsscsmod','vsslssmod','vsscpmod','vssttmod','vssamod','seraphguide','seraphguidepackage',
  'simplevoicechat','vscnlangpack','vscnlangpackupdater','betterbonfires','immersivemapsapi','vsdirector','seraphstatushud',
  'offlinenospoil','vscngroundworks','survivalcomplements']) {
  assert(slugs.includes(id) && selfDeveloped.includes('/mods/entries/'+id+')'), 'Project missing from core index: '+id)
}
for (const [page, countPattern, rowPattern] of [
  ['technology', /共 (\d+) 张卡片/, /^\| .*?<br>/gm],
  ['achievements', /筛选出 \*\*(\d+) 项/, /^\| .*?<br><code>/gm],
  ['workshops', /筛选了 (\d+) 个实操示范/, /^### /gm]
]) {
  const article = read('docs/guide/'+page+'.md')
  const count = Number(article.match(countPattern)?.[1])
  assert(count>0 && article.match(rowPattern)?.length===count, page+' row count')
}
assert.equal(read('docs/develop/food-calibration.md').split('<!-- generated:start -->')[1]
  .split('<!-- generated:end -->')[0].match(/^\| `/gm).length, data.calibrations.length)
assert.deepEqual(settings.immersivemapsapi.files, ['immersivemapsapi-client.json','immersivemapsapi-server.json'])
assert(!settings.vsscpmod.files.includes('vsscpmod-quarry-carry.json'))
assert(!read('docs/guide/metric-sources.md').includes('石板负重'))
assert(Object.keys(commandBook).every(id=>slugs.includes(id)))
const expectedConfigPages=[]
for(const mod of slugs) {
  const entry=read('docs/mods/entries/'+mod+'.md')
  assert(entry.includes('| 声明运行端 |') && entry.includes('| 声明依赖 |'), mod+' installation requirements')
  for(const anchor of ['guide','settings','commands']) assert(entry.includes('{#'+anchor+'}'),mod+' '+anchor)
  assert(entriesIndex.includes('/mods/entries/'+mod+'#commands)') && settingsIndex.includes('/mods/entries/'+mod+'#settings)'),mod)
  const commands=commandBook[mod] || []
  assert.equal(new Set(commands.map(c=>c[0])).size,commands.length,mod)
  for(const [syntax,role,purpose,example] of commands) {
    assert(role && purpose && example && example.split(' ')[0]===syntax.split(' ')[0],syntax)
    assert(!/[<>\[\]]/.test(example),example)
  }
  const commandRows=entry.split('{#commands}')[1].split('\n').filter(l=>l.startsWith('| <code>'))
  assert.equal(commandRows.length,commands.length,mod)
  for(const d of settings[mod].definitions) assert(d.fields.every(f=>f[4]?.trim()),mod+' world settings')
  for(const name of settings[mod].assets) {
    if(name.endsWith('/configlib-patches.json')) continue
    const fields=settings[mod].resourceFields[name]
    assert(Object.keys(fields).length && Object.values(fields).every(s=>s.trim()),name)
  }
  for(const name of settings[mod].files || []) {
    const slug=createHash('sha256').update(name).digest('hex').slice(0,12)
    expectedConfigPages.push(slug)
    const page=read('docs/reference/configs/'+slug+'.md')
    const rows=page.split(/\r?\n/).filter(l=>l.startsWith('| <code>'))
    for (const row of rows) {
      const key = row.split('</code>')[0]
      if (/(password|token|credential|privatekey|authkey|websocketurl|audiodevice|microphonedevice|directory|path)$/i.test(key)) {
        assert(row.includes('<code>已隐藏</code>'), name+' private setting')
      }
    }
    assert(rows.length && rows.every(l=>/^\| <code>.*<\/code> \| \w+ \| <code>.*<\/code> \| .+ \|$/.test(l)),name)
  }
}
assert.deepEqual(pages('docs/reference/configs'),expectedConfigPages.sort())
// Public pages and downloads must not expose extraction paths or package evidence.
const publicFiles=[]
const walkPublic=dir=>{for(const e of fs.readdirSync(dir,{withFileTypes:true})) {
  if(e.name==='.vitepress') continue
  const p=path.join(dir,e.name)
  if(e.isDirectory()) walkPublic(p)
  else if(/\.(md|json)$/.test(p)) publicFiles.push(p)
}}
walkPublic('docs')
for(const file of publicFiles) {
  const text=read(file)
  assert(!/(?<![\w:/])[A-Za-z]:[\\/]/.test(text),file+': local drive path')
  assert(!/本机目录已省略|package-evidence:start|SHA-256|\/develop\/source-inventory|\/develop\/sources\/|\/develop\/maintenance/.test(text),file+': extraction provenance')
  assert(!/[\w/-]+\.cs(?::\d+|[<\x60])/.test(text),file+': source file citation')
}
const diseases=read('docs/guide/diseases.md')
assert.equal((diseases.match(/^### .*\{#/gm)||[]).length,21)
assert(diseases.includes('不是感染概率'))
// Validate internal links and fragments in rendered HTML, including old anchors.
const dist='docs/.vitepress/dist'
const base=process.env.WIKI_BASE || '/'
assert(base.startsWith('/') && base.endsWith('/'), 'WIKI_BASE must start and end with /')
if (fs.existsSync(dist)) {
  const files=[]
  const walk=dir=>{for(const e of fs.readdirSync(dir,{withFileTypes:true})) { const p=path.join(dir,e.name); if(e.isDirectory()) walk(p); else if(p.endsWith('.html')) files.push(p) }}
  walk(dist)
  const anchors=new Map(files.map(p=>[path.resolve(p),new Set([...read(p).matchAll(/\bid="([^"]+)"/g)].map(m=>m[1]))]))
  const errors=[]
  for (const file of files) for (const [,raw] of read(file).matchAll(/\bhref="([^"\s]+)"/g)) {
    if (/^(https?:|mailto:|data:|javascript:|\/\/)/.test(raw)) continue
    const [url,hash]=raw.split('#')
    let clean=decodeURIComponent(url.split('?')[0])
    if (clean.startsWith('/') && base !== '/') {
      if (!clean.startsWith(base)) {
        errors.push(file+': link outside deployment base '+raw)
        continue
      }
      clean='/'+clean.slice(base.length)
    }
    let target=clean ? path.resolve(clean.startsWith('/')?dist:path.dirname(file),clean.replace(/^\//,'')) : path.resolve(file)
    if (fs.existsSync(target) && fs.statSync(target).isDirectory()) target=path.join(target,'index.html')
    if (!fs.existsSync(target) && !path.extname(target)) target+='.html'
    if (!fs.existsSync(target)) errors.push(file+': missing '+raw)
    else if (hash && anchors.has(target) && !anchors.get(target).has(decodeURIComponent(hash))) errors.push(file+': missing anchor '+raw)
  }
  assert.equal(errors.length,0,errors.slice(0,30).join('\n'))
  console.log('Checked rendered pages:',files.length)
}
console.log('Navigation, public metadata, current API, disease anchors and catalogue coverage OK')
