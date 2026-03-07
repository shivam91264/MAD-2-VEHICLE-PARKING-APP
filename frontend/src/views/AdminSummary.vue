<template>
  <div>
    <Navbar />
    <div class="container my-5">
      <div class="mb-4">
        <router-link to="/admin/dashboard" class="text-decoration-none text-primary fw-semibold"> <i class="bi bi-arrow-left-circle me-2"></i>Back to Admin Dashboard </router-link>
      </div>

      <section class="text-center mb-5">
        <h2 class="fw-bold">Admin Analytics</h2>
        <p class="text-muted">An overview of parking lot occupancy and performance.</p>
        <div class="mt-4">
          <button @click="downloadPDFReport" class="btn btn-primary" :disabled="loading || !!error"> <i class="bi bi-download me-2"></i>Download Report </button>
        </div>
      </section>

      <div v-if="loading" class="text-center my-5">
        <div class="spinner-border text-primary" role="status">
          <span class="visually-hidden">Loading...</span>
        </div>
        <p class="mt-2 text-muted">Fetching parking lot data...</p>
      </div>
      <div v-else-if="error" class="alert alert-danger text-center my-5" role="alert">
        {{ error }}
      </div>

      <section v-else class="charts-section">
        <div class="row g-4">
          <div class="col-lg-7">
            <div class="card p-4 h-100">
              <h5 class="fw-semibold mb-3">Parking Lot Occupancy</h5>
              <canvas id="lotOccupancyChart"></canvas>
            </div>
          </div>
          <div class="col-lg-5">
            <div class="card p-4 h-100">
              <h5 class="fw-semibold mb-3">Overall Spot Status</h5>
              <canvas id="spotStatusChart"></canvas>
            </div>
          </div>
        </div>
      </section>

    </div>
    <Footer />
  </div>
</template>

<script>
import Navbar from '../components/Navbar.vue';
import Footer from '../components/Footer.vue';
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
      error: null,
      lotOccupancyChartInstance: null,
      spotStatusChartInstance: null,
    };
  },
  async mounted() {
    await this.fetchParkingLotsData();

    if (this.parkingLotsData.length > 0 && !this.error) {
      this.$nextTick(() => {
        this.createLotOccupancyChart();
        this.createSpotStatusChart();
      });
    }
  },
  beforeUnmount() {
    if (this.lotOccupancyChartInstance) {
      this.lotOccupancyChartInstance.destroy();
    }
    if (this.spotStatusChartInstance) {
      this.spotStatusChartInstance.destroy();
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

        const response = await fetch('http://127.0.0.1:5000/admin/stats', {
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
        this.parkingLotsData = data;
      } catch (error) {
        console.error('Error fetching parking lot data:', error);
        this.error = `Failed to load data: ${error.message}. Please try again later.`;
      } finally {
        this.loading = false;
      }
    },

    createLotOccupancyChart() {
      const ctx = document.getElementById('lotOccupancyChart');
      if (!ctx) return;

      if (this.lotOccupancyChartInstance) {
        this.lotOccupancyChartInstance.destroy();
      }

      this.lotOccupancyChartInstance = new Chart(ctx, {
        type: 'bar',
        data: {
          labels: this.parkingLotsData.map(lot => lot.name),
          datasets: [{
            label: 'Occupied Spots',
            data: this.parkingLotsData.map(lot => lot.occupied),
            backgroundColor: 'rgba(255, 99, 132, 0.6)',
            borderColor: 'rgba(255, 99, 132, 1)',
            borderWidth: 1
          }, {
            label: 'Available Spots',
            data: this.parkingLotsData.map(lot => lot.totalSpots - lot.occupied),
            backgroundColor: 'rgba(75, 192, 192, 0.6)',
            borderColor: 'rgba(75, 192, 192, 1)',
            borderWidth: 1
          }]
        },
        options: {
          responsive: true,
          maintainAspectRatio: false,
          scales: {
            x: { stacked: true },
            y: { stacked: true, beginAtZero: true }
          }
        }
      });
    },

    createSpotStatusChart() {
      const ctx = document.getElementById('spotStatusChart');
      if (!ctx) return;

      if (this.spotStatusChartInstance) {
        this.spotStatusChartInstance.destroy();
      }

      const totalOccupied = this.parkingLotsData.reduce((sum, lot) => sum + lot.occupied, 0);
      const totalSpots = this.parkingLotsData.reduce((sum, lot) => sum + lot.totalSpots, 0);
      const totalAvailable = totalSpots - totalOccupied;

      this.spotStatusChartInstance = new Chart(ctx, {
        type: 'doughnut',
        data: {
          labels: ['Occupied', 'Available'],
          datasets: [{
            label: 'Spot Status',
            data: [totalOccupied, totalAvailable],
            backgroundColor: [
              'rgba(255, 99, 132, 0.7)',
              'rgba(75, 192, 192, 0.7)'
            ],
            hoverOffset: 4
          }]
        },
        options: {
          responsive: true,
          maintainAspectRatio: false,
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
.card {
  border-radius: 0.75rem;
  border: 1px solid #e9ecef;
  box-shadow: 0 4px 6px rgba(0, 0, 0, 0.05);
  transition: all 0.2s ease-in-out;
}

.card:hover {
    transform: translateY(-5px);
    box-shadow: 0 12px 16px rgba(0,0,0,0.1);
}

.charts-section .col-lg-7,
.charts-section .col-lg-5 {
  display: flex;
}

.charts-section .card {
  flex-grow: 1;
}

.card canvas {
  max-height: 400px;
  width: 100% !important;
  height: auto !important;
}

.btn-primary {
    background-color: #0d6efd;
    border-color: #0d6efd;
    font-weight: 500;
    transition: background-color 0.2s, border-color 0.2s;
}

.btn-primary:hover {
    background-color: #0b5ed7;
    border-color: #0a58ca;
}

.btn-primary:disabled {
    background-color: #6c757d;
    border-color: #6c757d;
    cursor: not-allowed;
}
</style>
