<template>
  <div>
    <Navbar />

    <div class="container my-5">
      <section class="page-header text-center mb-5">
        <h2 class="fw-bold">Your Parking Summary</h2>
        <p class="text-muted">An overview of your recent parking activity and expenses.</p>
        <button class="btn btn-outline-primary mt-3" @click="downloadPDFHistory" :disabled="exporting_pdf">
          <span v-if="exporting_pdf" class="spinner-border spinner-border-sm" aria-hidden="true"></span>
          <i v-else class="bi bi-download me-2"></i>
          {{ exporting_pdf ? 'Exporting...' : 'Download Full History' }}
        </button>
      </section>

      <section class="key-stats-cards mb-5">
        <div class="row gy-4">
          <div class="col-md-4">
            <div class="card p-3 text-center h-100 shadow-sm">
              <div class="card-body">
                <p class="text-muted mb-2">Total Spent (This Month)</p>
                <h3 class="fw-bold">₹{{ totalSpentThisMonth }}</h3>
              </div>
            </div>
          </div>
          <div class="col-md-4">
            <div class="card p-3 text-center h-100 shadow-sm">
              <div class="card-body">
                <p class="text-muted mb-2">Total Bookings (All Time)</p>
                <h3 class="fw-bold">{{ bookingHistory.length }}</h3>
              </div>
            </div>
          </div>
          <div class="col-md-4">
            <div class="card p-3 text-center h-100 shadow-sm">
              <div class="card-body">
                <p class="text-muted mb-2">Most Recent Booking</p>
                <h3 class="fw-bold">{{ mostRecentBookingLocation }}</h3>
              </div>
            </div>
          </div>
        </div>
      </section>

      <section class="charts-section">
        <div class="row g-4">
          <div class="col-lg-7">
            <div class="card p-4 h-100">
              <h5 class="fw-semibold mb-3">Monthly Spending</h5>
              <canvas id="monthlySpendingChart"></canvas>
            </div>
          </div>
          <div class="col-lg-5">
            <div class="card p-4 h-100">
              <h5 class="fw-semibold mb-3">Parking Lot Usage</h5>
              <canvas id="lotUsageChart"></canvas>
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
  name: 'UserReportsPage',
  components: {
    Navbar,
    Footer
  },
  data() {
    return {
      exporting_pdf: false, 
      bookingHistory: [], 
      monthlyChartInstance: null,
      lotUsageChartInstance: null,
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
        .reduce((total, booking) => total + booking.amount, 0)
        .toFixed(2);
    },
    
    mostRecentBookingLocation() {
      if (this.bookingHistory.length === 0) return 'N/A';
      const sortedHistory = [...this.bookingHistory].sort((a, b) => new Date(b.date) - new Date(a.date));
      return sortedHistory[0].location;
    }
  },
  async mounted() {
    await this.fetchUserSummary(); 
  },
  beforeUnmount() {
    if (this.monthlyChartInstance) this.monthlyChartInstance.destroy();
    if (this.lotUsageChartInstance) this.lotUsageChartInstance.destroy();
  },
  methods: {
    async fetchUserSummary() {
      const token = localStorage.getItem('authToken'); 
      if (!token) {
        console.error('Authentication token not found in local storage. API call aborted.');
        return;
      }

      try {
        const response = await fetch('http://127.0.0.1:5000/user_summary', {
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
        
        this.bookingHistory = data.map(booking => ({
          id: booking.id,
          date: booking.booking_time, 
          amount: booking.total_cost,
          location: booking.lot_info ? `${booking.lot_info.lot_name} (${booking.lot_info.address})` : 'Unknown Location',
          original_booking_data: booking 
        }));
        
        this.updateCharts();

      } catch (error) {
        console.error('Network or parsing error during fetchUserSummary:', error);
        this.bookingHistory = []; 
      }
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
      this.createMonthlySpendingChart();
      this.createLotUsageChart();
    },

    createMonthlySpendingChart() {
      const ctx = document.getElementById('monthlySpendingChart');
      if (!ctx) return;
      
      const spendingData = {
        'Jan': 0, 'Feb': 0, 'Mar': 0, 'Apr': 0, 'May': 0, 'Jun': 0, 
        'Jul': 0, 'Aug': 0, 'Sep': 0, 'Oct': 0, 'Nov': 0, 'Dec': 0
      };
      
      this.bookingHistory.forEach(booking => {
        const bookingDate = new Date(booking.date);
        if (!isNaN(bookingDate)) {
            const monthName = bookingDate.toLocaleString('default', { month: 'short' });
            if (bookingDate.getFullYear() === new Date().getFullYear()) {
                spendingData[monthName] += booking.amount;
            }
        }
      });

      this.monthlyChartInstance = new Chart(ctx, {
        type: 'bar',
        data: {
          labels: Object.keys(spendingData),
          datasets: [{
            label: 'Total Spending (₹)',
            data: Object.values(spendingData),
            backgroundColor: 'rgba(54, 162, 235, 0.6)',
            borderColor: 'rgba(54, 162, 235, 1)',
            borderWidth: 1
          }]
        },
        options: {
          responsive: true,
          scales: { y: { beginAtZero: true } }
        }
      });
    },

    createLotUsageChart() {
      const ctx = document.getElementById('lotUsageChart');
      if (!ctx) return;

      const lotUsageData = this.bookingHistory.reduce((acc, booking) => {
        if (booking.location) {
            acc[booking.location] = (acc[booking.location] || 0) + 1;
        }
        return acc;
      }, {});
      
      this.lotUsageChartInstance = new Chart(ctx, {
        type: 'doughnut',
        data: {
          labels: Object.keys(lotUsageData),
          datasets: [{
            label: 'Bookings',
            data: Object.values(lotUsageData),
            backgroundColor: [
              'rgba(255, 99, 132, 0.7)',
              'rgba(54, 162, 235, 0.7)',
              'rgba(255, 206, 86, 0.7)',
              'rgba(75, 192, 192, 0.7)',
              'rgba(153, 102, 255, 0.7)',
              'rgba(255, 159, 64, 0.7)'
            ],
            hoverOffset: 4
          }]
        },
        options: {
          responsive: true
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
              booking.amount.toFixed(2)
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
.card {
  border-radius: 0.75rem;
  border: 1px solid #e9ecef;
}
</style>
