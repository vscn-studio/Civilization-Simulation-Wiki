import { test, expect } from '@playwright/test'
import fs from 'node:fs'
const mods=JSON.parse(fs.readFileSync('docs/public/data/mod-catalogue.json','utf8'))
const nutrition=JSON.parse(fs.readFileSync('docs/public/data/nutrition-catalogue.json','utf8'))

const base = process.env.WIKI_BASE || '/'

test('发布路径下的导航、营养与模组数据', async ({ page }) => {
  const errors = []
  const failedResponses = []
  page.on('pageerror', error => errors.push(error.message))
  page.on('response', response => {
    if (response.status() >= 400) failedResponses.push(`${response.status()} ${response.url()}`)
  })
  await page.setViewportSize({ width: 1440, height: 900 })
  await page.goto(base)
  await page.locator('.VPNavBarMenu').getByRole('link', { name: '资料查询', exact: true }).click()
  await expect.poll(() => new URL(page.url()).pathname).toBe(`${base}reference/`)
  await page.goto(`${base}guide/food-catalogue.html`)
  await expect(page.getByText(`找到 ${nutrition.counts.records} 条记录`, { exact: false })).toBeVisible()
  await page.getByLabel('名称或代码').fill('胡萝卜')
  await expect(page.locator('.food-catalogue tbody tr').first()).toContainText('胡萝卜')
  await page.getByRole('button', { name: '校准与原版分支', exact: true }).click()
  await expect(page.getByText('找到 414 条记录', { exact: false })).toBeVisible()
  await page.getByRole('button', { name: '自选配料计算', exact: true }).click()
  await expect(page.locator('.meal-calculator .summary')).toBeVisible()
  await page.goto(`${base}mods/`)
  await expect(page.getByText(`${mods.length} 个模组`, { exact: true })).toBeVisible()
  const firstEntry = page.locator('.mod-catalogue tbody a').first()
  const entryTitle = await firstEntry.innerText()
  expect(await firstEntry.getAttribute('href')).toContain(`${base}mods/entries/`)
  await firstEntry.click()
  await expect(page.getByRole('heading', { level: 1, name: entryTitle })).toBeVisible()
  expect(errors).toEqual([])
  expect(failedResponses).toEqual([])
})

test('发布路径下搜索索引与结果跳转', async ({ page }) => {
  await page.goto(base)
  await page.locator('.VPNavBarSearch').getByRole('button').click()
  await page.locator('#localsearch-input').fill('旋毛虫')
  const result = page.locator('.VPLocalSearchBox a').filter({ hasText: '疾病' }).first()
  await expect(result).toBeVisible({ timeout: 20000 })
  await result.click()
  await expect.poll(() => new URL(page.url()).pathname).toBe(`${base}guide/diseases.html`)
  await expect(page.getByRole('heading', { level: 1, name: /疾病百科/ })).toBeVisible()
})

test('从新手页查看领地科技、个人成就和发言设置', async ({page}) => {
  await page.goto(base+'guide/start.html')
  const article = page.locator('.vp-doc')
  await article.getByRole('link',{name:'领地科技',exact:true}).click()
  await expect(article).toContainText('需完成「架起篝火」、「铺设床铺」、「放置木箱」')
  await article.getByRole('link',{name:'个人成就',exact:true}).first().click()
  await expect(article).toContainText('金石初鸣')
  await article.getByRole('link',{name:'领地科技树',exact:true}).first().click()
  await article.getByRole('link',{name:'语音发言键',exact:true}).click()
  await expect(page).toHaveURL(/\/guide\/tools\.html#voice$/)
  await expect(article).toContainText('仅当前频道')
})

test('从营地教程查烹饪配置和模块化床的工具标签', async ({page}) => {
  await page.goto(base+'pack/camp.html')
  const article = page.locator('.vp-doc')
  await article.getByRole('link',{name:'烹饪助手',exact:true}).click()
  await article.getByRole('link',{name:'cookui.json',exact:true}).click()
  await expect(article).toContainText('ShowOvenPanel')
  await page.goto(base+'reference/recipes/modularbeds.html')
  await article.locator('summary').first().click()
  await expect(article.locator('table').first()).toContainText('tool-saw')
  await expect(article.locator('#disassembly ~ table tbody tr')).toHaveCount(6)
  const rawRecipes = article.locator('#disassembly ~ details')
  await rawRecipes.locator('summary').click()
  const records = JSON.parse(await rawRecipes.locator('pre code').textContent())
  expect(records).toHaveLength(6 * 14 * 14)
  expect(records[0].ingredients.F.returnedStack.quantity).toBe(1)
})
