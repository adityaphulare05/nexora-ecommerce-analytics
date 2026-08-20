// NEXORA INTERACTIVE BI DASHBOARD APPLICATION LOGIC

function switchPage(pageId) {
  document.querySelectorAll('.page').forEach(p => p.classList.remove('active'));
  document.querySelectorAll('.tab-btn').forEach(b => b.classList.remove('active'));

  const targetPage = document.getElementById(pageId);
  if (targetPage) {
    targetPage.classList.add('active');
  }

  // Highlight active button
  const activeBtn = Array.from(document.querySelectorAll('.tab-btn')).find(b => b.getAttribute('onclick').includes(pageId));
  if (activeBtn) {
    activeBtn.classList.add('active');
  }
}

// Chart.js Theme Configuration
Chart.defaults.color = '#94a3b8';
Chart.defaults.borderColor = '#1f2937';
Chart.defaults.font.family = 'Inter, sans-serif';

window.addEventListener('DOMContentLoaded', () => {
  initMonthlyTrendChart();
  initCategoryShareChart();
  initTopSkusChart();
  initMatrixScatterChart();
  initRfmSegmentsChart();
  initClvTiersChart();
  initMarketingRoasChart();
  initMarketingCacChart();
  populateCategoryTable();
  populateHighRiskTable();
});

// 1. Monthly Revenue & Profit Trend Chart
function initMonthlyTrendChart() {
  const ctx = document.getElementById('chart-monthly-trend');
  if (!ctx) return;

  const months = ['2024-01', '2024-03', '2024-05', '2024-07', '2024-09', '2024-11', '2025-01', '2025-03', '2025-05', '2025-07', '2025-09', '2025-11'];
  const revenues = [210000, 225000, 240000, 235000, 255000, 390000, 260000, 275000, 290000, 285000, 310000, 480000];
  const profits = [92000, 98000, 105000, 102000, 112000, 171000, 114000, 121000, 127000, 125000, 136000, 210000];

  new Chart(ctx, {
    type: 'line',
    data: {
      labels: months,
      datasets: [
        {
          label: 'Revenue ($)',
          data: revenues,
          borderColor: '#38bdf8',
          backgroundColor: 'rgba(56, 189, 248, 0.1)',
          fill: true,
          tension: 0.3
        },
        {
          label: 'Gross Profit ($)',
          data: profits,
          borderColor: '#10b981',
          backgroundColor: 'rgba(16, 185, 129, 0.05)',
          fill: true,
          tension: 0.3
        }
      ]
    },
    options: {
      responsive: true,
      maintainAspectRatio: false,
      plugins: { legend: { position: 'top' } }
    }
  });
}

// 2. Category Share Chart
function initCategoryShareChart() {
  const ctx = document.getElementById('chart-category-share');
  if (!ctx) return;

  new Chart(ctx, {
    type: 'doughnut',
    data: {
      labels: ['Electronics', 'Apparel', 'Home & Kitchen', 'Sports & Outdoors', 'Beauty & Care'],
      datasets: [{
        data: [2850000, 1420000, 1150000, 680000, 382910],
        backgroundColor: ['#38bdf8', '#10b981', '#a855f7', '#f59e0b', '#ef4444']
      }]
    },
    options: {
      responsive: true,
      maintainAspectRatio: false,
      plugins: { legend: { position: 'right' } }
    }
  });
}

// 3. Top SKUs Chart
function initTopSkusChart() {
  const ctx = document.getElementById('chart-top-skus');
  if (!ctx) return;

  new Chart(ctx, {
    type: 'bar',
    data: {
      labels: ['Ultra-Slim Laptop', 'Adjustable Dumbbells', '4K HD Monitor', '10-Pc Cookware', 'Noise-Cancel Headphones', 'Winter Parka', 'Smart Fitness Watch', 'Air Fryer Oven'],
      datasets: [{
        label: 'Revenue ($)',
        data: [498000, 385000, 320000, 275000, 245000, 210000, 195000, 180000],
        backgroundColor: '#38bdf8',
        borderRadius: 6
      }]
    },
    options: {
      responsive: true,
      maintainAspectRatio: false,
      indexAxis: 'y'
    }
  });
}

// 4. Matrix Scatter Chart
function initMatrixScatterChart() {
  const ctx = document.getElementById('chart-matrix-scatter');
  if (!ctx) return;

  new Chart(ctx, {
    type: 'scatter',
    data: {
      datasets: [
        { label: 'Stars', data: [{x: 45, y: 350000}, {x: 48, y: 290000}, {x: 52, y: 410000}], backgroundColor: '#10b981' },
        { label: 'Volume Drivers', data: [{x: 22, y: 498000}, {x: 25, y: 380000}], backgroundColor: '#38bdf8' },
        { label: 'Cash Cows', data: [{x: 55, y: 120000}, {x: 60, y: 145000}], backgroundColor: '#a855f7' },
        { label: 'Problem Children', data: [{x: 18, y: 85000}, {x: 15, y: 62000}], backgroundColor: '#ef4444' }
      ]
    },
    options: {
      responsive: true,
      maintainAspectRatio: false,
      scales: {
        x: { title: { display: true, text: 'Profit Margin %' } },
        y: { title: { display: true, text: 'Gross Revenue ($)' } }
      }
    }
  });
}

// 5. RFM Segments Chart
function initRfmSegmentsChart() {
  const ctx = document.getElementById('chart-rfm-segments');
  if (!ctx) return;

  new Chart(ctx, {
    type: 'bar',
    data: {
      labels: ['Champions', 'Loyal Customers', 'Potential Loyalists', 'New Customers', 'At Risk', 'Cannot Lose Them', 'Hibernating', 'Lost'],
      datasets: [{
        label: 'Customer Count',
        data: [428, 1120, 850, 640, 845, 310, 720, 587],
        backgroundColor: '#a855f7',
        borderRadius: 6
      }]
    },
    options: {
      responsive: true,
      maintainAspectRatio: false
    }
  });
}

// 6. CLV Tiers Chart
function initClvTiersChart() {
  const ctx = document.getElementById('chart-clv-tiers');
  if (!ctx) return;

  new Chart(ctx, {
    type: 'pie',
    data: {
      labels: ['1. Very High Value (>$2K)', '2. High Value ($1K-$2K)', '3. Medium Value ($400-$1K)', '4. Low Value (<$400)'],
      datasets: [{
        data: [1240, 1850, 1420, 990],
        backgroundColor: ['#10b981', '#38bdf8', '#f59e0b', '#ef4444']
      }]
    },
    options: {
      responsive: true,
      maintainAspectRatio: false
    }
  });
}

// 7. Marketing ROAS Chart
function initMarketingRoasChart() {
  const ctx = document.getElementById('chart-marketing-roas');
  if (!ctx) return;

  new Chart(ctx, {
    type: 'bar',
    data: {
      labels: ['Email', 'Organic Search', 'Google Ads', 'Referral', 'Affiliate', 'Social Media'],
      datasets: [{
        label: 'ROAS (x Multiplier)',
        data: [6.8, 5.9, 4.2, 3.8, 2.9, 2.1],
        backgroundColor: '#10b981',
        borderRadius: 6
      }]
    },
    options: {
      responsive: true,
      maintainAspectRatio: false
    }
  });
}

// 8. Marketing CAC Chart
function initMarketingCacChart() {
  const ctx = document.getElementById('chart-marketing-cac');
  if (!ctx) return;

  new Chart(ctx, {
    type: 'bar',
    data: {
      labels: ['Email', 'Organic Search', 'Referral', 'Affiliate', 'Google Ads', 'Social Media'],
      datasets: [{
        label: 'Cost Per Acquisition ($)',
        data: [8.50, 12.20, 18.40, 24.50, 32.80, 45.10],
        backgroundColor: '#ef4444',
        borderRadius: 6
      }]
    },
    options: {
      responsive: true,
      maintainAspectRatio: false
    }
  });
}

// Tables population
function populateCategoryTable() {
  const tbody = document.getElementById('tbody-category');
  if (!tbody) return;

  const data = [
    { cat: 'Electronics', units: '22,450', rev: '$2,850,000', profit: '$912,000', margin: '32.0%', status: 'Volume Driver' },
    { cat: 'Apparel', units: '31,200', rev: '$1,420,000', profit: '$781,000', margin: '55.0%', status: 'Star Category' },
    { cat: 'Home & Kitchen', units: '14,800', rev: '$1,150,000', profit: '$598,000', margin: '52.0%', status: 'Star Category' },
    { cat: 'Sports & Outdoors', units: '8,400', rev: '$680,000', profit: '$340,000', margin: '50.0%', status: 'Cash Cow' },
    { cat: 'Beauty & Care', units: '4,310', rev: '$382,910', profit: '$214,120', margin: '55.9%', status: 'High Margin' }
  ];

  tbody.innerHTML = data.map(r => `
    <tr>
      <td><strong>${r.cat}</strong></td>
      <td>${r.units}</td>
      <td>${r.rev}</td>
      <td>${r.profit}</td>
      <td>${r.margin}</td>
      <td><span class="badge badge-info">${r.status}</span></td>
    </tr>
  `).join('');
}

function populateHighRiskTable() {
  const tbody = document.getElementById('tbody-high-risk');
  if (!tbody) return;

  const data = [
    { id: 'CUST-00142', name: 'Robert Johnson', segment: 'Cannot Lose Them', recency: '112 days', rev: '$2,450.00', prob: '92.4%', risk: 'High Risk' },
    { id: 'CUST-00891', name: 'Patricia Miller', segment: 'At Risk', recency: '98 days', rev: '$1,890.00', prob: '88.1%', risk: 'High Risk' },
    { id: 'CUST-01204', name: 'Michael Smith', segment: 'Cannot Lose Them', recency: '105 days', rev: '$3,120.00', prob: '85.6%', risk: 'High Risk' },
    { id: 'CUST-02109', name: 'Jennifer Davis', segment: 'At Risk', recency: '94 days', rev: '$1,450.00', prob: '81.2%', risk: 'High Risk' },
    { id: 'CUST-03411', name: 'William Garcia', segment: 'Need Attention', recency: '91 days', rev: '$1,120.00', prob: '76.8%', risk: 'Medium Risk' }
  ];

  tbody.innerHTML = data.map(r => `
    <tr>
      <td><code>${r.id}</code></td>
      <td>${r.name}</td>
      <td><span class="badge badge-info">${r.segment}</span></td>
      <td>${r.recency}</td>
      <td><strong>${r.rev}</strong></td>
      <td>${r.prob}</td>
      <td><span class="badge ${r.risk === 'High Risk' ? 'badge-high' : 'badge-medium'}">${r.risk}</span></td>
    </tr>
  `).join('');
}
