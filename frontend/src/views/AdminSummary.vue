<template>
  <div class="admin-summary-wrapper">
    <Navbar />

    <main class="admin-summary-page">
      <!-- PAGE HEADER -->
      <header class="page-header">
        <div class="container">
          <div class="mb-3">
            <router-link to="/admin/dashboard" class="back-link">
              <i class="bi bi-arrow-left"></i>
              <span>Back to Admin Dashboard</span>
            </router-link>
          </div>

          <div class="header-row">
            <div>
              <span class="role-badge mb-2">
                <i class="bi bi-bar-chart-line"></i>
                Analytics
              </span>
              <h1 class="page-title">Admin Analytics</h1>
              <p class="page-subtitle mb-0">
                See how your parking lots are being used and download a PDF
                summary whenever you need it.
              </p>
            </div>

            <button
              @click="downloadPDFReport"
              class="btn btn-download"
              :disabled="loading || !!error"
            >
              <i class="bi bi-download me-2"></i>
              Download Report
            </button>
          </div>
        </div>
      </header>

      <!-- MAIN CONTENT -->
      <section class="summary-content">
        <div class="container">
          <!-- LOADING STATE -->
          <div v-if="loading" class="state-card text-center">
            <div class="spinner-border state-spinner mb-3" role="status">
              <span class="visually-hidden">Loading...</span>
            </div>
            <h2 class="state-title">Loading parking data...</h2>
            <p class="state-text mb-0">
              Please wait a moment while we prepare your charts and totals.
            </p>
          </div>

          <!-- ERROR STATE -->
          <div
            v-else-if="error"
            class="alert-banner alert-banner-danger"
            role="alert"
          >
            <i class="bi bi-exclamation-triangle-fill"></i>
            <div>
              <strong class="alert-title">Could not load analytics</strong>
              <p class="alert-text mb-0">{{ error }}</p>
            </div>
          </div>

          <!-- EMPTY STATE -->
          <div
            v-else-if="parkingLotsData.length === 0"
            class="state-card text-center"
          >
            <div class="empty-icon mx-auto mb-3">
              <i class="bi bi-pie-chart"></i>
            </div>
            <h2 class="state-title">No parking data yet</h2>
            <p class="state-text mx-auto mb-4">
              Once parking lots are added to your dashboard, their occupancy
              charts and report totals will appear here.
            </p>
            <router-link to="/admin/dashboard" class="btn btn-secondary-link">
              <i class="bi bi-arrow-left me-2"></i>
              Go to Admin Dashboard
            </router-link>
          </div>

          <!-- ANALYTICS CONTENT -->
          <template v-else>
            <!-- KPI SUMMARY ROW -->
            <div class="row g-3 g-md-4 mb-4">
              <div class="col-6 col-lg-3">
                <div class="stat-card h-100">
                  <div class="stat-top">
                    <span class="stat-label">Total Lots</span>
                    <div class="stat-icon icon-navy">
                      <i class="bi bi-p-square-fill"></i>
                    </div>
                  </div>
                  <div class="stat-value">{{ parkingLotsData.length }}</div>
                  <p class="stat-hint mb-0">Included in report</p>
                </div>
              </div>

              <div class="col-6 col-lg-3">
                <div class="stat-card h-100">
                  <div class="stat-top">
                    <span class="stat-label">Total Spots</span>
                    <div class="stat-icon icon-blue">
                      <i class="bi bi-grid-3x3-gap-fill"></i>
                    </div>
                  </div>
                  <div class="stat-value">{{ totalSpots }}</div>
                  <p class="stat-hint mb-0">Combined capacity</p>
                </div>
              </div>

              <div class="col-6 col-lg-3">
                <div class="stat-card h-100">
                  <div class="stat-top">
                    <span class="stat-label">Occupied Spots</span>
                    <div class="stat-icon icon-danger">
                      <i class="bi bi-car-front-fill"></i>
                    </div>
                  </div>
                  <div class="stat-value">{{ totalOccupied }}</div>
                  <p class="stat-hint mb-0">{{ occupancyPercent }}% full right now</p>
                </div>
              </div>

              <div class="col-6 col-lg-3">
                <div class="stat-card h-100">
                  <div class="stat-top">
                    <span class="stat-label">Available Spots</span>
                    <div class="stat-icon icon-success">
                      <i class="bi bi-check-circle-fill"></i>
                    </div>
                  </div>
                  <div class="stat-value">{{ totalAvailable }}</div>
                  <p class="stat-hint mb-0">Ready for parking</p>
                </div>
              </div>
            </div>

            <!-- CHARTS SECTION -->
            <section class="charts-section mb-4">
              <div class="row g-4">
                <!-- BAR CHART: OCCUPANCY BY LOT -->
                <div class="col-lg-7">
                  <div class="chart-card h-100">
                    <div class="chart-card-header">
                      <div>
                        <h2 class="section-title mb-0">Occupancy by Lot</h2>
                        <p class="section-subtitle mb-0">
                          Occupied and open spaces compared across each lot.
                        </p>
                      </div>

                      <div class="chart-legend">
                        <span class="legend-item">
                          <span class="legend-dot dot-occupied"></span>
                          Occupied
                        </span>
                        <span class="legend-item">
                          <span class="legend-dot dot-available"></span>
                          Available
                        </span>
                      </div>
                    </div>

                    <div class="chart-card-body">
                      <div class="chart-wrapper bar-chart-wrapper">
                        <canvas
                          id="lotOccupancyChart"
                          ref="lotOccupancyChart"
                        ></canvas>
                      </div>
                    </div>
                  </div>
                </div>

                <!-- DOUGHNUT CHART: OVERALL SPOT STATUS -->
                <div class="col-lg-5">
                  <div class="chart-card h-100">
                    <div class="chart-card-header">
                      <div>
                        <h2 class="section-title mb-0">Overall Spot Status</h2>
                        <p class="section-subtitle mb-0">
                          Share of all parking spaces currently in use.
                        </p>
                      </div>
                    </div>

                    <div class="chart-card-body doughnut-card-body">
                      <div
                        class="chart-wrapper doughnut-wrapper"
                        v-show="totalSpots > 0"
                      >
                        <canvas
                          id="spotStatusChart"
                          ref="spotStatusChart"
                        ></canvas>
                        <div class="doughnut-center" aria-hidden="true">
                          <span class="doughnut-percent">
                            {{ occupancyPercent }}%
                          </span>
                          <span class="doughnut-label">occupied</span>
                        </div>
                      </div>

                      <div
                        v-if="totalSpots === 0"
                        class="text-center py-5 text-muted small"
                      >
                        No spots are configured across these lots yet.
                      </div>

                      <!-- CLEAN SUMMARY LEGEND -->
                      <div class="status-breakdown-grid">
                        <div class="breakdown-tile">
                          <div class="breakdown-label-row">
                            <span class="legend-dot dot-occupied"></span>
                            <span>Occupied</span>
                          </div>
                          <div class="breakdown-count">{{ totalOccupied }}</div>
                        </div>

                        <div class="breakdown-tile">
                          <div class="breakdown-label-row">
                            <span class="legend-dot dot-available"></span>
                            <span>Available</span>
                          </div>
                          <div class="breakdown-count">{{ totalAvailable }}</div>
                        </div>
                      </div>
                    </div>
                  </div>
                </div>
              </div>
            </section>

            <!-- LOT BREAKDOWN TABLE (Mirrors PDF Report Data) -->
            <section class="table-card">
              <div class="table-card-header">
                <div>
                  <div class="d-flex align-items-center gap-2 flex-wrap">
                    <h2 class="section-title mb-0">Lot Breakdown</h2>
                    <span class="count-pill">
                      {{ parkingLotsData.length }}
                      {{ parkingLotsData.length === 1 ? 'lot' : 'lots' }}
                    </span>
                  </div>
                  <p class="section-subtitle mb-0">
                    The same figures included when you download the PDF report.
                  </p>
                </div>

                <span class="pdf-note d-none d-md-inline-flex">
                  <i class="bi bi-file-earmark-pdf"></i>
                  Matches PDF export
                </span>
              </div>

              <div class="table-responsive">
                <table class="table breakdown-table align-middle mb-0">
                  <thead>
                    <tr>
                      <th scope="col">Parking Lot</th>
                      <th scope="col">Total Spots</th>
                      <th scope="col">Occupied</th>
                      <th scope="col">Available</th>
                      <th scope="col">Usage</th>
                      <th scope="col" class="text-end">Status</th>
                    </tr>
                  </thead>
                  <tbody>
                    <tr v-for="(lot, index) in parkingLotsData" :key="index">
                      <td>
                        <div class="lot-name-cell">
                          <div class="lot-avatar" aria-hidden="true">P</div>
                          <span class="lot-name-text">{{ lot.name }}</span>
                        </div>
                      </td>

                      <td class="fw-semibold">{{ lot.totalSpots }}</td>

                      <td>{{ lot.occupied }}</td>

                      <td>{{ Math.max(0, lot.totalSpots - lot.occupied) }}</td>

                      <td>
                        <div class="usage-cell">
                          <div class="usage-track">
                            <div
                              class="usage-fill"
                              :class="
                                lot.totalSpots > 0 &&
                                lot.occupied >= lot.totalSpots
                                  ? 'usage-fill-full'
                                  : ''
                              "
                              :style="{
                                width:
                                  (lot.totalSpots > 0
                                    ? Math.min(
                                        100,
                                        Math.max(
                                          0,
                                          Math.round(
                                            (lot.occupied / lot.totalSpots) *
                                              100
                                          )
                                        )
                                      )
                                    : 0) + '%'
                              }"
                            ></div>
                          </div>
                          <span class="usage-percent">
                            {{
                              lot.totalSpots > 0
                                ? Math.min(
                                    100,
                                    Math.max(
                                      0,
                                      Math.round(
                                        (lot.occupied / lot.totalSpots) * 100
                                      )
                                    )
                                  )
                                : 0
                            }}%
                          </span>
                        </div>
                      </td>

                      <td class="text-end">
                        <span
                          class="status-pill"
                          :class="
                            lot.totalSpots > 0 && lot.occupied >= lot.totalSpots
                              ? 'pill-full'
                              : lot.totalSpots > 0 &&
                                  lot.occupied / lot.totalSpots >= 0.75
                                ? 'pill-busy'
                                : 'pill-open'
                          "
                        >
                          {{
                            lot.totalSpots > 0 && lot.occupied >= lot.totalSpots
                              ? 'Full'
                              : lot.totalSpots > 0 &&
                                  lot.occupied / lot.totalSpots >= 0.75
                                ? 'Filling up'
                                : 'Open'
                          }}
                        </span>
                      </td>
                    </tr>
                  </tbody>

                  <tfoot>
                    <tr class="totals-row">
                      <td>Totals</td>
                      <td>{{ totalSpots }}</td>
                      <td>{{ totalOccupied }}</td>
                      <td>{{ totalAvailable }}</td>
                      <td>{{ occupancyPercent }}% occupied</td>
                      <td class="text-end">
                        <span class="totals-tag">All lots</span>
                      </td>
                    </tr>
                  </tfoot>
                </table>
              </div>
            </section>
          </template>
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

export default {
  name: 'AdminSummaryPage',
  components: {
    Navbar,
    Footer
  },
  data() {
    return {
      parkingLotsData: [],
      loading: true,
      error: null
    };
  },
  computed: {
    totalSpots() {
      return this.parkingLotsData.reduce((sum, lot) => sum + (Number(lot.totalSpots) || 0), 0);
    },
    totalOccupied() {
      return this.parkingLotsData.reduce((sum, lot) => sum + (Number(lot.occupied) || 0), 0);
    },
    totalAvailable() {
      return Math.max(0, this.totalSpots - this.totalOccupied);
    },
    occupancyPercent() {
      if (this.totalSpots === 0) return 0;
      return Math.min(100, Math.max(0, Math.round((this.totalOccupied / this.totalSpots) * 100)));
    }
  },
  created() {
    // Kept outside data() so Vue 3 does not wrap Chart.js instances in a Proxy
    this.lotOccupancyChartInstance = null;
    this.spotStatusChartInstance = null;
    this.isUnmounted = false;
  },
  async mounted() {
    await this.fetchParkingLotsData();

    if (this.parkingLotsData.length > 0 && !this.error) {
      await this.$nextTick();
      requestAnimationFrame(() => {
        if (!this.isUnmounted) {
          this.renderCharts();
        }
      });
    }
  },
  beforeUnmount() {
    this.isUnmounted = true;
    if (this.lotOccupancyChartInstance) {
      this.lotOccupancyChartInstance.destroy();
      this.lotOccupancyChartInstance = null;
    }
    if (this.spotStatusChartInstance) {
      this.spotStatusChartInstance.destroy();
      this.spotStatusChartInstance = null;
    }
  },
  methods: {
    async fetchParkingLotsData() {
      this.loading = true;
      this.error = null;
      try {
        const token = localStorage.getItem('authToken');
        if (!token) {
          this.error = 'Authentication token not found. Please log in.';
          this.loading = false;
          return;
        }

        const response = await fetch(`${API_BASE_URL}/admin/stats`, {
          method: 'GET',
          headers: {
            'Content-Type': 'application/json',
            'Authorization': `Bearer ${token}`
          }
        });

        if (!response.ok) {
          const errorData = await response.json();
          throw new Error(errorData.message || `HTTP error! Status: ${response.status}`);
        }

        const data = await response.json();
        this.parkingLotsData = Array.isArray(data) ? data : [];
      } catch (error) {
        console.error('Error fetching parking lot data:', error);
        this.error = `Failed to load data: ${error.message}. Please try again later.`;
      } finally {
        this.loading = false;
      }
    },

    renderCharts() {
      try {
        this.createLotOccupancyChart();
      } catch (error) {
        console.error('Error creating lot occupancy chart:', error);
      }

      try {
        this.createSpotStatusChart();
      } catch (error) {
        console.error('Error creating spot status chart:', error);
      }
    },

    createLotOccupancyChart() {
      const canvas = this.$refs.lotOccupancyChart || document.getElementById('lotOccupancyChart');
      if (!canvas) return;
      const ctx = canvas.getContext('2d');
      if (!ctx) return;

      if (this.lotOccupancyChartInstance) {
        this.lotOccupancyChartInstance.destroy();
        this.lotOccupancyChartInstance = null;
      }

      const fontFamily = "'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif";
      const labels = this.parkingLotsData.map(lot => lot.name || 'Unnamed Lot');
      const occupiedData = this.parkingLotsData.map(lot => Number(lot.occupied) || 0);
      const availableData = this.parkingLotsData.map(lot =>
        Math.max(0, (Number(lot.totalSpots) || 0) - (Number(lot.occupied) || 0))
      );

      this.lotOccupancyChartInstance = new Chart(ctx, {
        type: 'bar',
        data: {
          labels,
          datasets: [{
            label: 'Occupied Spots',
            data: occupiedData,
            backgroundColor: '#2563EB',
            hoverBackgroundColor: '#1D4ED8',
            borderWidth: 0,
            borderRadius: (context) =>
              availableData[context.dataIndex] === 0 ? { topLeft: 6, topRight: 6 } : 0,
            maxBarThickness: 56
          }, {
            label: 'Available Spots',
            data: availableData,
            backgroundColor: '#16A34A',
            hoverBackgroundColor: '#15803D',
            borderWidth: 0,
            borderRadius: { topLeft: 6, topRight: 6 },
            maxBarThickness: 56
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
              displayColors: true,
              boxPadding: 5
            }
          },
          scales: {
            x: {
              stacked: true,
              border: { display: false },
              grid: { display: false, drawBorder: false },
              ticks: {
                color: '#475569',
                font: { family: fontFamily, size: 12, weight: '500' }
              }
            },
            y: {
              stacked: true,
              beginAtZero: true,
              grace: '8%',
              border: { display: false },
              grid: {
                color: '#E2E8F0',
                drawBorder: false
              },
              ticks: {
                precision: 0,
                color: '#64748B',
                font: { family: fontFamily, size: 12 },
                padding: 8
              }
            }
          }
        }
      });
    },

    createSpotStatusChart() {
      const canvas = this.$refs.spotStatusChart || document.getElementById('spotStatusChart');
      if (!canvas) return;
      const ctx = canvas.getContext('2d');
      if (!ctx) return;

      if (this.spotStatusChartInstance) {
        this.spotStatusChartInstance.destroy();
        this.spotStatusChartInstance = null;
      }

      const totalOccupied = this.totalOccupied;
      const totalSpots = this.totalSpots;
      const totalAvailable = this.totalAvailable;

      if (totalSpots <= 0) return;

      const hasBothSlices = totalOccupied > 0 && totalAvailable > 0;
      const fontFamily = "'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif";

      this.spotStatusChartInstance = new Chart(ctx, {
        type: 'doughnut',
        data: {
          labels: ['Occupied', 'Available'],
          datasets: [{
            label: 'Spot Status',
            data: [totalOccupied, totalAvailable],
            backgroundColor: ['#2563EB', '#16A34A'],
            hoverBackgroundColor: ['#1D4ED8', '#15803D'],
            borderColor: '#FFFFFF',
            borderWidth: hasBothSlices ? 3 : 0,
            hoverOffset: hasBothSlices ? 6 : 2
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
              displayColors: true,
              boxPadding: 5,
              callbacks: {
                label: (context) => {
                  const value = Number(context.raw) || 0;
                  const pct = Math.round((value / totalSpots) * 100);
                  return ` ${context.label}: ${value} spots (${pct}%)`;
                }
              }
            }
          }
        }
      });
    },

    downloadPDFReport() {
      if (!this.parkingLotsData || this.parkingLotsData.length === 0) {
        alert('No data available to generate a report.');
        return;
      }

      try {
        const doc = new jsPDF();
        const reportTitle = "Monthly Activity Report";
        const generatedDate = new Date().toLocaleDateString();

        doc.setFontSize(22);
        doc.text(reportTitle, 105, 20, { align: 'center' });
        doc.setFontSize(10);
        doc.text(`Generated on: ${generatedDate}`, 105, 27, { align: 'center' });        
        doc.setFontSize(16);
        doc.text("Detailed Activity Breakdown", 14, 40);

        const tableColumns = ["Parking Lot Name", "Total Spots", "Occupied", "Available"];
        const tableRows = [];

        this.parkingLotsData.forEach(lot => {
          const lotData = [
            lot.name,
            lot.totalSpots,
            lot.occupied,
            lot.totalSpots - lot.occupied
          ];
          tableRows.push(lotData);
        });

        const totalOccupied = this.parkingLotsData.reduce((sum, lot) => sum + lot.occupied, 0);
        const totalSpots = this.parkingLotsData.reduce((sum, lot) => sum + lot.totalSpots, 0);
        const totalAvailable = totalSpots - totalOccupied;
        
        autoTable(doc, {
          head: [tableColumns],
          body: tableRows,
          startY: 50, 
          theme: 'grid',
          headStyles: { fillColor: [41, 128, 185], textColor: 255 },
          foot: [
            [{ content: 'TOTALS', colSpan: 1, styles: { halign: 'right', fontStyle: 'bold' } },
             { content: totalSpots, styles: { fontStyle: 'bold' } },
             { content: totalOccupied, styles: { fontStyle: 'bold' } },
             { content: totalAvailable, styles: { fontStyle: 'bold' } }]
          ],
          footStyles: { fillColor: [236, 240, 241], textColor: 0 },
        });

        const filename = `Monthly_Activity_Report_${new Date().toISOString().slice(0, 10)}.pdf`;
        doc.save(filename);

      } catch (error) {
        console.error("Failed to generate PDF:", error);
        alert("An error occurred while generating the PDF report. Please check the console for details.");
      }
    }
  }
};
</script>

<style scoped>
/* Shell & Design Tokens */
.admin-summary-wrapper {
  min-height: 100vh;
  display: flex;
  flex-direction: column;
  background-color: #f8fafc;
}

.admin-summary-page {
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
  --success-border: #bbf7d0;
  --warning: #b45309;
  --warning-soft: #fffbeb;
  --warning-border: #fde68a;
  --danger: #dc2626;
  --danger-soft: #fef2f2;
  --danger-border: #fecaca;
  --radius-card: 16px;
  --radius-btn: 10px;
  --shadow-sm: 0 1px 2px rgba(15, 23, 42, 0.04), 0 4px 14px rgba(15, 23, 42, 0.04);

  flex: 1;
  font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto,
    'Helvetica Neue', Arial, sans-serif;
  color: var(--text-primary);
  background-color: var(--bg-page);
  overflow-x: hidden;
}

/* Header Band */
.page-header {
  background-color: var(--bg-card);
  border-bottom: 1px solid var(--border-subtle);
  padding: 2rem 0 2.25rem;
}

.back-link {
  display: inline-flex;
  align-items: center;
  gap: 0.45rem;
  font-size: 0.9rem;
  font-weight: 500;
  color: var(--text-secondary);
  text-decoration: none;
  transition: color 0.15s ease;
}

.back-link:hover {
  color: var(--brand-blue);
}

.header-row {
  display: flex;
  align-items: flex-end;
  justify-content: space-between;
  gap: 1.25rem;
  flex-wrap: wrap;
}

.role-badge {
  display: inline-flex;
  align-items: center;
  gap: 0.4rem;
  font-size: 0.78rem;
  font-weight: 600;
  color: var(--brand-navy);
  background-color: #eef2ff;
  padding: 0.3rem 0.75rem;
  border-radius: 999px;
}

.page-title {
  font-size: clamp(1.55rem, 2.6vw, 2rem);
  font-weight: 700;
  line-height: 1.25;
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

.btn-download {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  min-height: 44px;
  padding: 0.6rem 1.35rem;
  font-size: 0.92rem;
  font-weight: 600;
  color: #ffffff;
  background-color: var(--brand-blue);
  border: 1px solid var(--brand-blue);
  border-radius: var(--radius-btn);
  box-shadow: 0 2px 6px rgba(37, 99, 235, 0.22);
  white-space: nowrap;
  transition: background-color 0.15s ease, border-color 0.15s ease,
    box-shadow 0.15s ease, transform 0.15s ease;
}

.btn-download:hover:not(:disabled) {
  background-color: var(--brand-blue-hover);
  border-color: var(--brand-blue-hover);
  color: #ffffff;
  box-shadow: 0 4px 10px rgba(37, 99, 235, 0.28);
  transform: translateY(-1px);
}

.btn-download:disabled {
  background-color: #cbd5e1;
  border-color: #cbd5e1;
  color: #64748b;
  cursor: not-allowed;
  box-shadow: none;
}

/* Main Content */
.summary-content {
  padding: 2rem 0 4rem;
}

/* States */
.state-card {
  background-color: var(--bg-card);
  border: 1px solid var(--border-subtle);
  border-radius: var(--radius-card);
  padding: 4.25rem 1.5rem;
  box-shadow: var(--shadow-sm);
}

.state-spinner {
  width: 2.25rem;
  height: 2.25rem;
  color: var(--brand-blue);
}

.empty-icon {
  width: 56px;
  height: 56px;
  border-radius: 14px;
  background-color: var(--brand-blue-soft);
  color: var(--brand-blue);
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 1.5rem;
}

.state-title {
  font-size: 1.1rem;
  font-weight: 600;
  color: var(--brand-navy);
  margin-bottom: 0.35rem;
}

.state-text {
  font-size: 0.92rem;
  color: var(--text-secondary);
  max-width: 420px;
}

.btn-secondary-link {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  min-height: 42px;
  padding: 0.55rem 1.25rem;
  font-size: 0.9rem;
  font-weight: 600;
  color: var(--brand-navy);
  background-color: #ffffff;
  border: 1px solid #cbd5e1;
  border-radius: var(--radius-btn);
  text-decoration: none;
  transition: background-color 0.15s ease, border-color 0.15s ease;
}

.btn-secondary-link:hover {
  background-color: #f1f5f9;
  border-color: #94a3b8;
  color: var(--brand-navy);
}

.alert-banner {
  display: flex;
  align-items: flex-start;
  gap: 0.85rem;
  padding: 1.1rem 1.25rem;
  border-radius: 12px;
  border: 1px solid transparent;
}

.alert-banner-danger {
  background-color: var(--danger-soft);
  border-color: var(--danger-border);
  color: #991b1b;
}

.alert-banner-danger i {
  font-size: 1.15rem;
  color: var(--danger);
  margin-top: 0.1rem;
  flex-shrink: 0;
}

.alert-title {
  display: block;
  font-size: 0.94rem;
  font-weight: 600;
  margin-bottom: 0.15rem;
}

.alert-text {
  font-size: 0.9rem;
  line-height: 1.5;
}

/* KPI Stat Cards */
.stat-card {
  background-color: var(--bg-card);
  border: 1px solid var(--border-subtle);
  border-radius: var(--radius-card);
  padding: 1.35rem 1.4rem;
  box-shadow: var(--shadow-sm);
}

.stat-top {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 0.5rem;
  margin-bottom: 0.85rem;
}

.stat-label {
  font-size: 0.85rem;
  font-weight: 600;
  color: var(--text-secondary);
}

.stat-icon {
  flex-shrink: 0;
  width: 38px;
  height: 38px;
  border-radius: 10px;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 1.08rem;
}

.icon-navy {
  background-color: #eef2ff;
  color: var(--brand-navy);
}

.icon-blue {
  background-color: var(--brand-blue-soft);
  color: var(--brand-blue);
}

.icon-danger {
  background-color: var(--danger-soft);
  color: var(--danger);
}

.icon-success {
  background-color: var(--success-soft);
  color: var(--success);
}

.stat-value {
  font-size: clamp(1.55rem, 2.4vw, 2rem);
  font-weight: 700;
  line-height: 1.15;
  letter-spacing: -0.02em;
  color: var(--brand-navy);
  margin-bottom: 0.25rem;
}

.stat-hint {
  font-size: 0.82rem;
  color: var(--text-secondary);
}

/* Chart Cards */
.chart-card {
  background-color: var(--bg-card);
  border: 1px solid var(--border-subtle);
  border-radius: var(--radius-card);
  box-shadow: var(--shadow-sm);
  display: flex;
  flex-direction: column;
  overflow: hidden;
}

.chart-card-header {
  display: flex;
  align-items: flex-start;
  justify-content: space-between;
  gap: 1rem;
  flex-wrap: wrap;
  padding: 1.35rem 1.5rem 1.1rem;
  border-bottom: 1px solid #f1f5f9;
}

.section-title {
  font-size: 1.08rem;
  font-weight: 700;
  color: var(--brand-navy);
}

.section-subtitle {
  font-size: 0.86rem;
  color: var(--text-secondary);
  margin-top: 0.2rem;
}

.chart-legend {
  display: flex;
  align-items: center;
  gap: 1rem;
  flex-wrap: wrap;
  padding-top: 0.15rem;
}

.legend-item {
  display: inline-flex;
  align-items: center;
  gap: 0.4rem;
  font-size: 0.82rem;
  font-weight: 500;
  color: #475569;
}

.legend-dot {
  width: 9px;
  height: 9px;
  border-radius: 50%;
  flex-shrink: 0;
}

.dot-occupied {
  background-color: var(--brand-blue);
}

.dot-available {
  background-color: var(--success);
}

.chart-card-body {
  flex: 1;
  padding: 1.35rem 1.5rem 1.5rem;
  display: flex;
  flex-direction: column;
  justify-content: center;
}

.chart-wrapper {
  position: relative;
  width: 100%;
}

.bar-chart-wrapper {
  height: 310px;
}

.doughnut-card-body {
  justify-content: space-between;
  gap: 1.25rem;
}

.doughnut-wrapper {
  height: 225px;
  width: 100%;
  max-width: 260px;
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

.doughnut-percent {
  font-size: 1.85rem;
  font-weight: 700;
  line-height: 1.1;
  letter-spacing: -0.02em;
  color: var(--brand-navy);
}

.doughnut-label {
  font-size: 0.8rem;
  font-weight: 500;
  color: var(--text-secondary);
  margin-top: 0.15rem;
}

.status-breakdown-grid {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 0.75rem;
}

.breakdown-tile {
  background-color: #f8fafc;
  border: 1px solid var(--border-subtle);
  border-radius: 12px;
  padding: 0.8rem 1rem;
}

.breakdown-label-row {
  display: flex;
  align-items: center;
  gap: 0.45rem;
  font-size: 0.82rem;
  font-weight: 500;
  color: var(--text-secondary);
  margin-bottom: 0.25rem;
}

.breakdown-count {
  font-size: 1.25rem;
  font-weight: 700;
  color: var(--brand-navy);
  line-height: 1.2;
}

/* Breakdown Table Card */
.table-card {
  background-color: var(--bg-card);
  border: 1px solid var(--border-subtle);
  border-radius: var(--radius-card);
  box-shadow: var(--shadow-sm);
  overflow: hidden;
}

.table-card-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 1rem;
  padding: 1.35rem 1.5rem;
  border-bottom: 1px solid var(--border-subtle);
}

.count-pill {
  font-size: 0.76rem;
  font-weight: 600;
  color: var(--brand-navy);
  background-color: #f1f5f9;
  border: 1px solid var(--border-subtle);
  padding: 0.2rem 0.65rem;
  border-radius: 999px;
}

.pdf-note {
  display: inline-flex;
  align-items: center;
  gap: 0.4rem;
  font-size: 0.8rem;
  font-weight: 500;
  color: var(--text-secondary);
  background-color: #f8fafc;
  border: 1px solid var(--border-subtle);
  padding: 0.35rem 0.75rem;
  border-radius: 999px;
  white-space: nowrap;
}

.pdf-note i {
  color: var(--danger);
}

.breakdown-table {
  min-width: 720px;
  margin: 0;
}

.breakdown-table thead th {
  background-color: #f8fafc;
  color: var(--text-secondary);
  font-size: 0.74rem;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.05em;
  padding: 0.9rem 1.25rem;
  border-bottom: 1px solid var(--border-subtle);
  white-space: nowrap;
}

.breakdown-table thead th:first-child,
.breakdown-table tbody td:first-child,
.breakdown-table tfoot td:first-child {
  padding-left: 1.5rem;
}

.breakdown-table thead th:last-child,
.breakdown-table tbody td:last-child,
.breakdown-table tfoot td:last-child {
  padding-right: 1.5rem;
}

.breakdown-table tbody td {
  padding: 1rem 1.25rem;
  border-bottom: 1px solid #f1f5f9;
  font-size: 0.92rem;
  color: var(--text-primary);
}

.breakdown-table tbody tr:hover {
  background-color: #f8fafc;
}

.breakdown-table tbody tr:last-child td {
  border-bottom: 0;
}

.lot-name-cell {
  display: flex;
  align-items: center;
  gap: 0.7rem;
}

.lot-avatar {
  flex-shrink: 0;
  width: 34px;
  height: 34px;
  border-radius: 9px;
  background: linear-gradient(135deg, #172554 0%, #1e3a8a 100%);
  color: #ffffff;
  font-size: 0.88rem;
  font-weight: 700;
  display: flex;
  align-items: center;
  justify-content: center;
}

.lot-name-text {
  font-weight: 600;
  color: var(--brand-navy);
}

.usage-cell {
  display: flex;
  align-items: center;
  gap: 0.65rem;
  min-width: 145px;
}

.usage-track {
  flex: 1;
  height: 6px;
  background-color: #e2e8f0;
  border-radius: 999px;
  overflow: hidden;
}

.usage-fill {
  height: 100%;
  background-color: var(--brand-blue);
  border-radius: 999px;
}

.usage-fill-full {
  background-color: var(--danger);
}

.usage-percent {
  font-size: 0.82rem;
  font-weight: 600;
  color: #475569;
  min-width: 34px;
  text-align: right;
}

.status-pill {
  display: inline-block;
  font-size: 0.74rem;
  font-weight: 600;
  padding: 0.22rem 0.65rem;
  border-radius: 999px;
  white-space: nowrap;
}

.pill-open {
  background-color: var(--success-soft);
  color: #15803d;
  border: 1px solid var(--success-border);
}

.pill-busy {
  background-color: var(--warning-soft);
  color: var(--warning);
  border: 1px solid var(--warning-border);
}

.pill-full {
  background-color: var(--danger-soft);
  color: var(--danger);
  border: 1px solid var(--danger-border);
}

.totals-row td {
  background-color: #f8fafc;
  border-top: 1px solid var(--border-subtle);
  padding: 0.95rem 1.25rem;
  font-size: 0.9rem;
  font-weight: 700;
  color: var(--brand-navy);
}

.totals-tag {
  font-size: 0.74rem;
  font-weight: 600;
  color: var(--text-secondary);
  background-color: #e2e8f0;
  padding: 0.2rem 0.6rem;
  border-radius: 999px;
}

/* Responsive Adjustments */
@media (max-width: 767.98px) {
  .page-header {
    padding: 1.5rem 0 1.75rem;
  }

  .header-row {
    flex-direction: column;
    align-items: stretch;
  }

  .btn-download {
    width: 100%;
  }

  .summary-content {
    padding: 1.5rem 0 3rem;
  }

  .stat-card {
    padding: 1.1rem 1rem;
  }

  .stat-icon {
    width: 34px;
    height: 34px;
    font-size: 0.98rem;
  }

  .chart-card-header,
  .chart-card-body,
  .table-card-header {
    padding-left: 1.25rem;
    padding-right: 1.25rem;
  }

  .bar-chart-wrapper {
    height: 260px;
  }

  .doughnut-wrapper {
    height: 205px;
  }

  .breakdown-table thead th:first-child,
  .breakdown-table tbody td:first-child,
  .breakdown-table tfoot td:first-child {
    padding-left: 1.25rem;
  }

  .breakdown-table thead th:last-child,
  .breakdown-table tbody td:last-child,
  .breakdown-table tfoot td:last-child {
    padding-right: 1.25rem;
  }
}

@media (max-width: 420px) {
  .stat-label {
    font-size: 0.78rem;
  }

  .stat-hint {
    font-size: 0.75rem;
  }
}
</style>