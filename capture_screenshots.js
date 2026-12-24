const puppeteer = require('puppeteer-core');
const fs = require('fs');
const path = require('path');

const EDGE_PATH = 'C:\\Program Files (x86)\\Microsoft\\Edge\\Application\\msedge.exe';
const OUTPUT_DIR = path.join(__dirname, 'report_assets');

if (!fs.existsSync(OUTPUT_DIR)) {
  fs.mkdirSync(OUTPUT_DIR, { recursive: true });
}

async function capture() {
  console.log('Launching browser...');
  const browser = await puppeteer.launch({
    executablePath: EDGE_PATH,
    headless: 'new',
    args: ['--no-sandbox', '--disable-setuid-sandbox', '--window-size=1280,900']
  });

  const page = await browser.newPage();

  // 1. Admin Login Page
  console.log('Capturing admin login...');
  await page.setViewport({ width: 1280, height: 800 });
  await page.goto('http://localhost:3000/admin', { waitUntil: 'networkidle0' });
  await page.screenshot({ path: path.join(OUTPUT_DIR, 'shot_admin_login.png'), fullPage: false });

  // 2. Perform Login to get token and reach dashboard
  console.log('Logging in...');
  await page.type('input[type="text"]', 'admin');
  await page.type('input[type="password"]', 'admin123');
  await Promise.all([
    page.click('button[type="submit"]'),
    page.waitForNavigation({ waitUntil: 'networkidle0' })
  ]);
  await new Promise(r => setTimeout(r, 2000));

  // 3. Admin Dashboard - Links Tab
  console.log('Capturing admin dashboard links tab...');
  await page.screenshot({ path: path.join(OUTPUT_DIR, 'shot_admin_dashboard_links.png') });

  // 4. Admin Dashboard - Open Add Link Modal
  console.log('Opening Add Link modal...');
  const addBtn = await page.$('button'); // Let's find button with text 'Tambah Link'
  const buttons = await page.$$('button');
  for (const btn of buttons) {
    const text = await page.evaluate(el => el.textContent, btn);
    if (text && text.includes('Tambah Link')) {
      await btn.click();
      break;
    }
  }
  await new Promise(r => setTimeout(r, 600));
  await page.screenshot({ path: path.join(OUTPUT_DIR, 'shot_admin_modal_link.png') });

  // Close modal or reload
  await page.keyboard.press('Escape');
  await new Promise(r => setTimeout(r, 500));

  // 5. Admin Dashboard - Profile Tab
  console.log('Capturing admin profile tab...');
  const profileTab = await page.evaluate(() => {
    const btns = Array.from(document.querySelectorAll('button'));
    const b = btns.find(el => el.textContent.includes('Profil'));
    if (b) { b.click(); return true; }
    return false;
  });
  await new Promise(r => setTimeout(r, 1000));
  await page.screenshot({ path: path.join(OUTPUT_DIR, 'shot_admin_profile.png') });

  // 6. Public Page - Mobile View
  console.log('Capturing public mobile page...');
  const mobilePage = await browser.newPage();
  await mobilePage.setViewport({ width: 420, height: 900, isMobile: true });
  await mobilePage.goto('http://localhost:3000/public', { waitUntil: 'networkidle0' });
  await new Promise(r => setTimeout(r, 1500));
  await mobilePage.screenshot({ path: path.join(OUTPUT_DIR, 'shot_public_mobile.png') });

  // 7. Public Page - Desktop View
  console.log('Capturing public desktop page...');
  const desktopPage = await browser.newPage();
  await desktopPage.setViewport({ width: 1280, height: 900 });
  await desktopPage.goto('http://localhost:3000/public', { waitUntil: 'networkidle0' });
  await new Promise(r => setTimeout(r, 1500));
  await desktopPage.screenshot({ path: path.join(OUTPUT_DIR, 'shot_public_desktop.png') });

  // 8. Public Page - Bottom Sheet / Gallery click
  console.log('Capturing public bottom sheet / gallery...');
  const cardClicked = await mobilePage.evaluate(() => {
    // find a gallery link card
    const cards = Array.from(document.querySelectorAll('button, div[role="button"], a'));
    const item = cards.find(el => el.textContent.includes('Beverages') || el.textContent.includes('Wellness') || el.textContent.includes('Wine'));
    if (item) {
      item.click();
      return true;
    }
    return false;
  });
  await new Promise(r => setTimeout(r, 1000));
  await mobilePage.screenshot({ path: path.join(OUTPUT_DIR, 'shot_public_bottomsheet.png') });

  // 9. Public Page - Lightbox open
  console.log('Capturing lightbox...');
  const imgClicked = await mobilePage.evaluate(() => {
    const imgs = document.querySelectorAll('img');
    if (imgs.length > 2) {
      imgs[2].click();
      return true;
    }
    return false;
  });
  await new Promise(r => setTimeout(r, 1000));
  await mobilePage.screenshot({ path: path.join(OUTPUT_DIR, 'shot_public_lightbox.png') });

  await browser.close();
  console.log('All screenshots captured successfully in', OUTPUT_DIR);
}

capture().catch(err => {
  console.error('Error during capture:', err);
  process.exit(1);
});
