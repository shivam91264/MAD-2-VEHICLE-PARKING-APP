<template>
  <div class="reports-page-wrapper">
    <Navbar />

    <main class="reports-page">
      <!-- PAGE HEADER -->
      <header class="page-header">
        <div class="container">
          <div class="header-flex">
            <div>
              <span class="eyebrow-badge mb-2">
                <i class="bi bi-bar-chart-line" aria-hidden="true"></i>
                Summary
              </span>
              <h1 class="page-title">Your Parking Summary</h1>
              <p class="page-subtitle mb-0">
                See how much you spend and which parking lots you use most.
              </p>
            </div>

            <button
              type="button"
              class="btn btn-primary btn-export"
              @click="downloadPDFHistory"
              :disabled="exporting_pdf"
            >
              <span
                v-if="exporting_pdf"
                class="spinner-border spinner-border-sm me-2"
                aria-hidden="true"
              ></span>
              <i v-else class="bi bi-download me-2" aria-hidden="true"></i>
              <span>
                {{ exporting_pdf ? 'Exporting...' : 'Download Full History' }}
              </span>
            </button>
          </div>
        </div>
      </header>

      <!-- MAIN CONTENT -->
      <section class="page-content">
        <div class="container">
          <!-- KEY STATS CARDS -->
          <section class="key-stats-cards mb-4">
            <div class="row g-3">
              <div class="col-6 col-md-4">
                <div class="stat-card">
                  <div class="stat-icon icon-blue" aria-hidden="true">
                    <i class="bi bi-wallet2"></i>
                  </div>
                  <div class="min-w-0">
                    <span class="stat-label">Total Spent (This Month)</span>
                    <span class="stat-value">₹{{ totalSpentThisMonth }}</span>
                  </div>
                </div>
              </div>

              <div class="col-6 col-md-4">
                <div class="stat-card">
                  <div class="stat-icon icon-green" aria-hidden="true">
                    <i class="bi bi-calendar-check"></i>
                  </div>
                  <div class="min-w-0">
                    <span class="stat-label">Total Bookings (All Time)</span>
                    <span class="stat-value">{{ bookingHistory.length }}</span>
                  </div>
                </div>
              </div>

              <div class="col-12 col-md-4">
                <div class="stat-card">
                  <div class="stat-icon icon-navy" aria-hidden="true">
                    <i class="bi bi-geo-alt-fill"></i>
                  </div>
                  <div class="min-w-0">
                    <span class="stat-label">Most Recent Booking</span>
                    <span
                      class="stat-value stat-value-location"
                      :class="{
                        'stat-value-empty': mostRecentBookingLocation === 'N/A'
                      }"
                    >
                      {{ mostRecentBookingLocation }}
                    </span>
                  </div>
                </div>
              </div>
            </div>
          </section>

          <!-- CHARTS SECTION -->
          <section class="charts-section">
            <div class="row g-4 align-items-stretch">
              <!-- Monthly Spending Bar Chart -->
              <div class="col-lg-7">
                <div class="panel-card h-100">
                  <div class="panel-header">
                    <div class="d-flex align-items-start gap-3">
                      <div class="section-icon" aria-hidden="true">
                        <i class="bi bi-bar-chart-fill"></i>
                      </div>
                      <div>
                        <h2 class="panel-title mb-0">Monthly Spending</h2>
                        <p class="panel-subtitle mb-0">
                          How much you spent each month this year.
                        </p>
                      </div>
                    </div>

                    <span class="range-pill">This year</span>
                  </div>

                  <div class="panel-body">
                    <div class="chart-canvas-wrap bar-chart-wrap">
                      <canvas
                        id="monthlySpendingChart"
                        ref="monthlySpendingChart"
                      ></canvas>
                    </div>

                    <p
                      v-if="currentYearSpendingTotal === 0"
                      class="chart-caption mb-0"
                    >
                      <i class="bi bi-info-circle" aria-hidden="true"></i>
                      <span>
                        No spending recorded this year yet. Bars will fill in
                        after your first booking.
                      </span>
                    </p>
                  </div>
                </div>
              </div>

              <!-- Parking Lot Usage Doughnut Chart -->
              <div class="col-lg-5">
                <div class="panel-card h-100">
                  <div class="panel-header">
                    <div class="d-flex align-items-start gap-3">
                      <div class="section-icon icon-slate" aria-hidden="true">
                        <i class="bi bi-pie-chart-fill"></i>
                      </div>
                      <div>
                        <h2 class="panel-title mb-0">Parking Lot Usage</h2>
                        <p class="panel-subtitle mb-0">
                          How often you park at each lot.
                        </p>
                      </div>
                    </div>

                    <span class="range-pill">All time</span>
                  </div>

                  <div class="panel-body doughnut-panel-body">
                    <div class="chart-canvas-wrap doughnut-wrap">
                      <canvas
                        id="lotUsageChart"
                        ref="lotUsageChart"
                      ></canvas>
                      <div class="doughnut-center" aria-hidden="true">
                        <span class="doughnut-count">
                          {{ bookingHistory.length }}
                        </span>
                        <span class="doughnut-label">
                          {{
                            bookingHistory.length === 1 ? 'booking' : 'bookings'
                          }}
                        </span>
                      </div>
                    </div>

                    <!-- Dynamic HTML legend keeps the doughnut hole centered -->
                    <ul
                      v-if="lotUsageEntries.length > 0"
                      class="lot-legend list-unstyled mb-0"
                    >
                      <li
                        v-for="entry in lotUsageEntries"
                        :key="entry.label"
                        class="lot-legend-item"
                      >
                        <span class="lot-legend-left">
                          <span
                            class="lot-legend-dot"
                            :style="{ backgroundColor: entry.color }"
                            aria-hidden="true"
                          ></span>
                          <span class="lot-legend-name">{{ entry.label }}</span>
                        </span>
                        <span class="lot-legend-count">{{ entry.count }}</span>
                      </li>
                    </ul>

                    <p v-else class="chart-caption mb-0">
                      <i class="bi bi-info-circle" aria-hidden="true"></i>
                      <span>
                        No bookings yet. Lots you visit will appear here.
                      </span>
                    </p>
                  </div>
                </div>
              </div>
            </div>
          </section>

          <!-- QUIET HELPER STRIP -->
          <div class="info-strip mt-4">
            <i class="bi bi-info-circle" aria-hidden="true"></i>
            <span>
              Need a copy for your records? Use Download Full History to save
              all your bookings as a PDF.
            </span>
          </div>
        </div>
      </section>
    </main>

    <Footer />
  </div>
</template>

<script>
import Navbar from '../components/Navbar.vue';
import Footer from '../components/Footer.vue';
import { API_BASE_URL } from '../api';
import Chart from 'chart.js/auto';
import jsPDF from 'jspdf';
import autoTable from 'jspdf-autotable';

const MONTH_LABELS = [
  'Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun',
  'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'
];

const LOT_CHART_COLORS = [
  '#2563EB',
  '#16A34A',
  '#F59E0B',
  '#6366F1',
  '#0EA5E9',
  '#EC4899',
  '#14B8A6',
  '#64748B'
];

export default {
  name: 'UserReportsPage',
  components: {
    Navbar,
    Footer
  },
  data() {
    return {
      exporting_pdf: false,
      bookingHistory: []
    };
  },
  computed: {
    totalSpentThisMonth() {
      const currentMonth = new Date().getMonth();
      const currentYear = new Date().getFullYear();

      return this.bookingHistory
        .filter(booking => {
          const bookingDate = new Date(booking.date);
          return !isNaN(bookingDate) && bookingDate.getMonth() === currentMonth && bookingDate.getFullYear() === currentYear;
        })
        .reduce((total, booking) => total + (Number(booking.amount) || 0), 0)
        .toFixed(2);
    },

    mostRecentBookingLocation() {
      if (this.bookingHistory.length === 0) return 'N/A';
      const sortedHistory = [...this.bookingHistory].sort((a, b) => new Date(b.date) - new Date(a.date));
      return sortedHistory[0].location;
    },

    currentYearSpendingTotal() {
      const currentYear = new Date().getFullYear();
      return this.bookingHistory.reduce((total, booking) => {
        const bookingDate = new Date(booking.date);
        if (!isNaN(bookingDate) && bookingDate.getFullYear() === currentYear) {
          return total + (Number(booking.amount) || 0);
        }
        return total;
      }, 0);
    },

    lotUsageEntries() {
      const lotUsageData = this.bookingHistory.reduce((acc, booking) => {
        if (booking.location) {
          acc[booking.location] = (acc[booking.location] || 0) + 1;
        }
        return acc;
      }, {});

      return Object.entries(lotUsageData).map(([label, count], index) => ({
        label,
        count,
        color: LOT_CHART_COLORS[index % LOT_CHART_COLORS.length]
      }));
    }
  },
  created() {
    // Keep Chart.js instances outside data() so Vue 3 does not wrap them in a Proxy
    this.monthlyChartInstance = null;
    this.lotUsageChartInstance = null;
    this.isUnmounted = false;
  },
  async mounted() {
    await this.fetchUserSummary();
  },
  beforeUnmount() {
    this.isUnmounted = true;
    if (this.monthlyChartInstance) {
      this.monthlyChartInstance.destroy();
      this.monthlyChartInstance = null;
    }
    if (this.lotUsageChartInstance) {
      this.lotUsageChartInstance.destroy();
      this.lotUsageChartInstance = null;
    }
  },
  methods: {
    async fetchUserSummary() {
      const token = localStorage.getItem('authToken');
      if (!token) {
        console.error('Authentication token not found in local storage. API call aborted.');
        await this.scheduleChartRender();
        return;
      }

      try {
        const response = await fetch(`${API_BASE_URL}/user_summary`, {
          headers: {
            'Authorization': `Bearer ${token}`
          }
        });

        if (!response.ok) {
          if (response.status === 401) {
            console.error('Unauthorized: Invalid or expired token. Please log in again.');
          } else {
            console.error(`HTTP error! status: ${response.status}`, await response.text());
          }
          this.bookingHistory = [];
          return;
        }

        const data = await response.json();

        this.bookingHistory = Array.isArray(data)
          ? data.map(booking => ({
              id: booking.id,
              date: booking.booking_time,
              amount: Number(booking.total_cost) || 0,
              location: booking.lot_info ? `${booking.lot_info.lot_name} (${booking.lot_info.address})` : 'Unknown Location',
              original_booking_data: booking
            }))
          : [];
      } catch (error) {
        console.error('Network or parsing error during fetchUserSummary:', error);
        this.bookingHistory = [];
      } finally {
        await this.scheduleChartRender();
      }
    },

    async scheduleChartRender() {
      await this.$nextTick();
      requestAnimationFrame(() => {
        if (!this.isUnmounted) {
          this.updateCharts();
        }
      });
    },

    updateCharts() {
      if (this.monthlyChartInstance) {
        this.monthlyChartInstance.destroy();
        this.monthlyChartInstance = null;
      }
      if (this.lotUsageChartInstance) {
        this.lotUsageChartInstance.destroy();
        this.lotUsageChartInstance = null;
      }

      try {
        this.createMonthlySpendingChart();
      } catch (error) {
        console.error('Error creating monthly spending chart:', error);
      }

      try {
        this.createLotUsageChart();
      } catch (error) {
        console.error('Error creating lot usage chart:', error);
      }
    },

    createMonthlySpendingChart() {
      const canvas = this.$refs.monthlySpendingChart || document.getElementById('monthlySpendingChart');
      if (!canvas) return;
      const ctx = canvas.getContext('2d');
      if (!ctx) return;

      const monthlyTotals = new Array(12).fill(0);
      const currentYear = new Date().getFullYear();

      this.bookingHistory.forEach(booking => {
        const bookingDate = new Date(booking.date);
        if (!isNaN(bookingDate) && bookingDate.getFullYear() === currentYear) {
          monthlyTotals[bookingDate.getMonth()] += Number(booking.amount) || 0;
        }
      });

      const hasSpending = monthlyTotals.some(val => val > 0);
      const fontFamily = "'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif";

      this.monthlyChartInstance = new Chart(ctx, {
        type: 'bar',
        data: {
          labels: MONTH_LABELS,
          datasets: [{
            label: 'Total Spending (₹)',
            data: monthlyTotals,
            backgroundColor: '#2563EB',
            hoverBackgroundColor: '#1D4ED8',
            borderWidth: 0,
            borderRadius: { topLeft: 6, topRight: 6 },
            maxBarThickness: 36
          }]
        },
        options: {
          responsive: true,
          maintainAspectRatio: false,
          interaction: {
            mode: 'index',
            intersect: false
          },
          plugins: {
            legend: {
              display: false
            },
            tooltip: {
              backgroundColor: '#172554',
              titleFont: { family: fontFamily, size: 13, weight: '600' },
              bodyFont: { family: fontFamily, size: 12 },
              padding: 12,
              cornerRadius: 8,
              callbacks: {
                label: (context) => {
                  const val = Number(context.raw) || 0;
                  return ` Spending: ₹${val.toFixed(2)}`;
                }
              }
            }
          },
          scales: {
            x: {
              border: { display: false },
              grid: { display: false, drawBorder: false },
              ticks: {
                color: '#475569',
                font: { family: fontFamily, size: 12, weight: '500' }
              }
            },
            y: {
              beginAtZero: true,
              suggestedMax: hasSpending ? undefined : 100,
              grace: hasSpending ? '10%' : 0,
              border: { display: false },
              grid: {
                color: '#E2E8F0',
                drawBorder: false
              },
              ticks: {
                color: '#64748B',
                font: { family: fontFamily, size: 12 },
                padding: 8,
                callback: (value) => `₹${value}`
              }
            }
          }
        }
      });
    },

    createLotUsageChart() {
      const canvas = this.$refs.lotUsageChart || document.getElementById('lotUsageChart');
      if (!canvas) return;
      const ctx = canvas.getContext('2d');
      if (!ctx) return;

      const entries = this.lotUsageEntries;
      const hasData = entries.length > 0;
      const totalBookings = entries.reduce((sum, item) => sum + item.count, 0);
      const fontFamily = "'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif";

      this.lotUsageChartInstance = new Chart(ctx, {
        type: 'doughnut',
        data: {
          labels: hasData ? entries.map(item => item.label) : ['No bookings yet'],
          datasets: [{
            label: 'Bookings',
            data: hasData ? entries.map(item => item.count) : [1],
            backgroundColor: hasData ? entries.map(item => item.color) : ['#E2E8F0'],
            hoverBackgroundColor: hasData ? entries.map(item => item.color) : ['#CBD5E1'],
            borderColor: '#FFFFFF',
            borderWidth: entries.length > 1 ? 3 : 0,
            hoverOffset: hasData ? 6 : 0
          }]
        },
        options: {
          responsive: true,
          maintainAspectRatio: false,
          cutout: '70%',
          plugins: {
            legend: {
              display: false
            },
            tooltip: {
              backgroundColor: '#172554',
              titleFont: { family: fontFamily, size: 13, weight: '600' },
              bodyFont: { family: fontFamily, size: 12 },
              padding: 12,
              cornerRadius: 8,
              displayColors: hasData,
              callbacks: {
                label: (context) => {
                  if (!hasData) return ' 0 bookings yet';
                  const count = Number(context.raw) || 0;
                  const pct = totalBookings > 0 ? Math.round((count / totalBookings) * 100) : 0;
                  const noun = count === 1 ? 'booking' : 'bookings';
                  return ` ${count} ${noun} (${pct}%)`;
                }
              }
            }
          }
        }
      });
    },

    downloadPDFHistory() {
      this.exporting_pdf = true;

      setTimeout(() => {
        try {
          const doc = new jsPDF();
          const reportTitle = "Your Full Parking History";
          const generatedDate = new Date().toLocaleDateString();

          doc.setFontSize(22);
          doc.text(reportTitle, 105, 20, { align: 'center' });
          doc.setFontSize(10);
          doc.text(`Generated on: ${generatedDate}`, 105, 27, { align: 'center' });

          const tableColumns = ["Booking ID", "Location", "Date", "Total Amount"];
          const tableRows = [];

          this.bookingHistory.forEach(booking => {
            const bookingData = [
              booking.id || 'N/A',
              booking.location || 'N/A',
              new Date(booking.date).toLocaleString() || 'N/A',
              (Number(booking.amount) || 0).toFixed(2)
            ];
            tableRows.push(bookingData);
          });

          autoTable(doc, {
            head: [tableColumns],
            body: tableRows,
            startY: 40,
            theme: 'grid',
            headStyles: { fillColor: [41, 128, 185], textColor: 255 },
          });

          doc.save("full_booking_history.pdf");

        } catch (error) {
          console.error("Failed to generate PDF:", error);
          alert("An error occurred while generating the PDF report.");
        } finally {
          this.exporting_pdf = false;
        }
      }, 500);
    }
  }
};
</script>

<style scoped>
/* Shell & Design Tokens */
.reports-page-wrapper {
  --brand-navy: #172554;
  --brand-blue: #2563eb;
  --brand-blue-hover: #1d4ed8;
  --brand-blue-soft: #eff6ff;
  --bg-page: #f8fafc;
  --bg-card: #ffffff;
  --text-primary: #1e293b;
  --text-secondary: #64748b;
  --border-subtle: #e2e8f0;
  --success: #16a34a;
  --success-soft: #f0fdf4;
  --radius-card: 16px;
  --radius-btn: 10px;
  --shadow-sm: 0 1px 2px rgba(15, 23, 42, 0.04), 0 4px 14px rgba(15, 23, 42, 0.04);

  min-height: 100vh;
  display: flex;
  flex-direction: column;
  background-color: var(--bg-page);
  overflow-x: clip;
}

.reports-page {
  flex: 1;
  font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto,
    'Helvetica Neue', Arial, sans-serif;
  color: var(--text-primary);
  background-color: var(--bg-page);
}

/* Header Band */
.page-header {
  background-color: var(--bg-card);
  border-bottom: 1px solid var(--border-subtle);
  padding: 2rem 0 2.15rem;
}

.header-flex {
  display: flex;
  align-items: flex-end;
  justify-content: space-between;
  gap: 1.25rem;
  flex-wrap: wrap;
}

.eyebrow-badge {
  display: inline-flex;
  align-items: center;
  gap: 0.4rem;
  font-size: 0.78rem;
  font-weight: 600;
  color: var(--brand-blue);
  background-color: var(--brand-blue-soft);
  padding: 0.3rem 0.75rem;
  border-radius: 999px;
}

.page-title {
  font-size: clamp(1.55rem, 2.6vw, 2rem);
  font-weight: 700;
  line-height: 1.22;
  letter-spacing: -0.02em;
  color: var(--brand-navy);
  margin-bottom: 0.35rem;
}

.page-subtitle {
  font-size: 0.96rem;
  line-height: 1.55;
  color: var(--text-secondary);
  max-width: 560px;
}

.btn-export {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  min-height: 44px;
  padding: 0.6rem 1.3rem;
  font-size: 0.91rem;
  font-weight: 600;
  color: #ffffff;
  background-color: var(--brand-blue);
  border: 1px solid var(--brand-blue);
  border-radius: var(--radius-btn);
  box-shadow: 0 2px 6px rgba(37, 99, 235, 0.22);
  white-space: nowrap;
  transition: background-color 0.15s ease, border-color 0.15s ease,
    box-shadow 0.15s ease;
}

.btn-export:hover:not(:disabled) {
  background-color: var(--brand-blue-hover);
  border-color: var(--brand-blue-hover);
  color: #ffffff;
  box-shadow: 0 4px 10px rgba(37, 99, 235, 0.28);
}

.btn-export:focus-visible {
  outline: none;
  box-shadow: 0 0 0 3px rgba(37, 99, 235, 0.28);
}

.btn-export:disabled {
  background-color: #93c5fd;
  border-color: #93c5fd;
  color: #ffffff;
  cursor: not-allowed;
  box-shadow: none;
  opacity: 1;
}

/* Main Content */
.page-content {
  padding: 2rem 0 4rem;
}

/* Stat Cards */
.stat-card {
  display: flex;
  align-items: center;
  gap: 0.95rem;
  height: 100%;
  background-color: var(--bg-card);
  border: 1px solid var(--border-subtle);
  border-radius: 14px;
  padding: 1.1rem 1.25rem;
  box-shadow: var(--shadow-sm);
}

.stat-icon {
  flex-shrink: 0;
  width: 44px;
  height: 44px;
  border-radius: 12px;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 1.18rem;
}

.icon-blue {
  background-color: var(--brand-blue-soft);
  color: var(--brand-blue);
}

.icon-green {
  background-color: var(--success-soft);
  color: var(--success);
}

.icon-navy {
  background-color: #f1f5f9;
  color: var(--brand-navy);
}

.stat-label {
  display: block;
  font-size: 0.8rem;
  font-weight: 500;
  color: var(--text-secondary);
  margin-bottom: 0.16rem;
}

.stat-value {
  display: block;
  font-size: 1.45rem;
  font-weight: 700;
  line-height: 1.18;
  color: var(--brand-navy);
  font-variant-numeric: tabular-nums;
  word-break: break-word;
}

.stat-value-location {
  font-size: 1.02rem;
  font-weight: 600;
  line-height: 1.38;
}

.stat-value-empty {
  color: #94a3b8;
  font-weight: 600;
}

/* Chart Panel Cards */
.panel-card {
  display: flex;
  flex-direction: column;
  background-color: var(--bg-card);
  border: 1px solid var(--border-subtle);
  border-radius: var(--radius-card);
  box-shadow: var(--shadow-sm);
  overflow: hidden;
}

.panel-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 0.85rem;
  flex-wrap: wrap;
  padding: 1.35rem 1.6rem;
  border-bottom: 1px solid var(--border-subtle);
  background-color: #ffffff;
}

.section-icon {
  flex-shrink: 0;
  width: 40px;
  height: 40px;
  border-radius: 10px;
  background-color: var(--brand-blue-soft);
  color: var(--brand-blue);
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 1.08rem;
}

.icon-slate {
  background-color: #f1f5f9;
  color: var(--brand-navy);
}

.panel-title {
  font-size: 1.08rem;
  font-weight: 700;
  color: var(--brand-navy);
}

.panel-subtitle {
  font-size: 0.85rem;
  color: var(--text-secondary);
  margin-top: 0.14rem;
}

.range-pill {
  display: inline-flex;
  align-items: center;
  font-size: 0.75rem;
  font-weight: 600;
  color: var(--text-secondary);
  background-color: #f8fafc;
  border: 1px solid var(--border-subtle);
  padding: 0.24rem 0.68rem;
  border-radius: 999px;
  white-space: nowrap;
}

.panel-body {
  flex: 1;
  display: flex;
  flex-direction: column;
  justify-content: center;
  gap: 1rem;
  padding: 1.4rem 1.6rem 1.5rem;
}

.doughnut-panel-body {
  justify-content: space-between;
  gap: 1.25rem;
}

/* Explicit Heights Required for Chart.js maintainAspectRatio: false */
.chart-canvas-wrap {
  position: relative;
  width: 100%;
  min-width: 0;
}

.chart-canvas-wrap canvas {
  display: block;
  width: 100%;
  height: 100%;
}

.bar-chart-wrap {
  height: 290px;
}

.doughnut-wrap {
  height: 225px;
  width: 100%;
  max-width: 245px;
  margin: 0 auto;
}

.doughnut-center {
  position: absolute;
  inset: 0;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  pointer-events: none;
  text-align: center;
}

.doughnut-count {
  font-size: 1.85rem;
  font-weight: 700;
  line-height: 1.1;
  letter-spacing: -0.02em;
  color: var(--brand-navy);
  font-variant-numeric: tabular-nums;
}

.doughnut-label {
  font-size: 0.8rem;
  font-weight: 500;
  color: var(--text-secondary);
  margin-top: 0.15rem;
}

/* Doughnut Legend */
.lot-legend {
  display: flex;
  flex-direction: column;
  gap: 0.55rem;
  max-height: 140px;
  overflow-y: auto;
  padding-top: 0.25rem;
}

.lot-legend-item {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 0.75rem;
  padding: 0.5rem 0.75rem;
  background-color: #f8fafc;
  border: 1px solid var(--border-subtle);
  border-radius: 9px;
}

.lot-legend-left {
  display: flex;
  align-items: center;
  gap: 0.55rem;
  min-width: 0;
}

.lot-legend-dot {
  flex-shrink: 0;
  width: 10px;
  height: 10px;
  border-radius: 50%;
}

.lot-legend-name {
  font-size: 0.84rem;
  font-weight: 500;
  color: var(--text-primary);
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.lot-legend-count {
  flex-shrink: 0;
  font-size: 0.82rem;
  font-weight: 700;
  color: var(--brand-navy);
  font-variant-numeric: tabular-nums;
}

/* Subtle Empty Caption Below Visible Graphs */
.chart-caption {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 0.42rem;
  font-size: 0.82rem;
  color: var(--text-secondary);
  text-align: center;
  background-color: #f8fafc;
  border: 1px solid var(--border-subtle);
  border-radius: 10px;
  padding: 0.55rem 0.85rem;
}

.chart-caption i {
  color: var(--brand-blue);
  flex-shrink: 0;
}

/* Helper Strip */
.info-strip {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 0.5rem;
  padding: 0.9rem 1.25rem;
  background-color: var(--bg-card);
  border: 1px solid var(--border-subtle);
  border-radius: 12px;
  font-size: 0.85rem;
  color: var(--text-secondary);
  text-align: center;
}

.info-strip i {
  color: var(--brand-blue);
  flex-shrink: 0;
}

/* Responsive Adjustments */
@media (max-width: 767.98px) {
  .page-content {
    padding: 1.6rem 0 3rem;
  }

  .panel-header {
    padding: 1.15rem 1.25rem;
  }

  .panel-body {
    padding: 1.25rem;
  }

  .bar-chart-wrap {
    height: 250px;
  }

  .doughnut-wrap {
    height: 205px;
  }
}

@media (max-width: 575.98px) {
  .page-header {
    padding: 1.5rem 0 1.65rem;
  }

  .btn-export {
    width: 100%;
  }

  .stat-card {
    padding: 0.9rem 1rem;
    gap: 0.72rem;
    align-items: flex-start;
  }

  .stat-icon {
    width: 38px;
    height: 38px;
    font-size: 1.02rem;
  }

  .stat-value {
    font-size: 1.22rem;
  }

  .stat-value-location {
    font-size: 0.96rem;
  }

  .doughnut-wrap {
    max-width: 220px;
  }

  .chart-caption,
  .info-strip {
    align-items: flex-start;
    text-align: left;
  }
}
</style>