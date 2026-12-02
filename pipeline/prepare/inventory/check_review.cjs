// Smoke-test the generated local review page. Pass the Playwright module directory.
const {chromium}=require(process.argv[2]);
const {pathToFileURL}=require('node:url');
const path=require('node:path');
const assert=require('node:assert/strict');
(async()=>{
 const browser=await chromium.launch({headless:true,channel:'msedge'});
 try {
  const page=await browser.newPage({viewport:{width:1280,height:850}});
  const errors=[];page.on('pageerror',e=>errors.push(e.message));
  await page.goto(pathToFileURL(path.join(__dirname,'output','review.html')).href);
  await page.locator('#search').fill('SecurityAlgorithmConfig');
  await page.waitForFunction(()=>document.querySelector('#count').textContent.length>0);
  assert.ok((await page.locator('#rows tr').count())>=2);
  await page.getByRole('button',{name:'cipheringAlgorithm',exact:true}).click();
  await page.locator('dialog[open]').waitFor();
  assert.match(await page.locator('#evidence').textContent(),/Indicates the ciphering algorithm/);
  assert.match(await page.locator('#details').textContent(),/Suggested comparison groups/);
  assert.match(await page.locator('#details').textContent(),/Terms and abbreviations/);
  await page.screenshot({path:path.join(__dirname,'output','review-desktop.png')});
  await page.getByRole('button',{name:'Close',exact:true}).click();
  await page.locator('#search').fill('t304');
  assert.ok((await page.locator('#rows tr').count())>0);
  await page.getByRole('button',{name:'t304',exact:true}).click();
  assert.doesNotMatch(await page.locator('#evidence').textContent(),/EUTRAN includes extended value/);
  await page.getByRole('button',{name:'Close',exact:true}).click();
  await page.locator('#search').fill('');
  await page.locator('#connection').selectOption('needs context check');
  assert.ok((await page.locator('#rows tr').count())>0);
  await page.setViewportSize({width:390,height:844});
  await page.screenshot({path:path.join(__dirname,'output','review-mobile.png')});
  assert.deepEqual(errors,[]);
  console.log('Review page passed: search, JSON details, grouping/glossary, context filter, LTE exclusion, mobile layout; no runtime errors.');
 } finally {await browser.close()}
})().catch(e=>{console.error(e.message);process.exitCode=1});
