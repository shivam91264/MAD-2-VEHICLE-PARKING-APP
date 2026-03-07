<template>
  <div>
    <Navbar />

    <div class="container my-5">
      <!-- HEADER PAGE & SEARCH BAR -->
      <section class="text-center mb-5">
        <h2 class="fw-bold">Find Your Perfect Parking Spot</h2>
        <p class="text-muted">Search for parking lots by name or location.</p>
      </section>
      
      <!-- PARKING LOTS LIST -->
      <section class="parking-lots-list">
        <div v-if="isLoading" class="text-center py-5">
            <div class="spinner-border text-primary" role="status">
                <span class="visually-hidden">Loading...</span>
            </div>
        </div>

        <div v-else-if="errorMessage" class="alert alert-danger text-center"> {{ errorMessage }} </div>

        <div v-else class="row gy-4">
          <div v-if="filteredLots.length === 0" class="col-12 text-center py-5">
            <p class="text-muted fs-5">Sorry, no parking lots found.</p>
          </div>
          <div v-for="lot in filteredLots" :key="lot.id" class="col-lg-4 col-md-6">
            <div class="card h-100 parking-lot-card">
              <img :src="lot.image_url" class="card-img-top" :alt="'Image of ' + lot.name">
              <div class="card-body d-flex flex-column">
                <h5 class="card-title fw-bold">{{ lot.name }}</h5>
                <p class="card-text text-muted small flex-grow-1"><i class="bi bi-geo-alt-fill me-1"></i>{{ lot.address }}</p>
                <div class="d-flex justify-content-between align-items-center mb-3">
                  <span class="fw-bold fs-5 text-primary">₹{{ lot.price }}/hr</span>
                  <span :class="lot.available_spots > 0 ? 'text-success' : 'text-danger'" class="fw-semibold">
                    {{ lot.available_spots > 0 ? `${lot.available_spots} spots available` : 'Full' }}
                  </span>
                </div>
                <button class="btn btn-primary w-100 mt-auto" :disabled="lot.available_spots === 0" @click="goToBookingPage(lot.id)"> Book Now </button>
              </div>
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
import axios from 'axios';

export default {
  name: 'ParkingLotsPage',
  components: {
    Navbar,
    Footer
  },
  data() {
    return {
      searchQuery: '',
      parkingLots: [],
      isLoading: false,
      errorMessage: ''
    };
  },
  computed: {
    filteredLots() {
      if (!this.searchQuery) {
        return this.parkingLots;
      }
      const lowerCaseQuery = this.searchQuery.toLowerCase();
      return this.parkingLots.filter(lot => 
        lot.name.toLowerCase().includes(lowerCaseQuery) ||
        lot.address.toLowerCase().includes(lowerCaseQuery)
      );
    }
  },
  methods: {
    async fetchParkingLots() {
      this.isLoading = true;
      this.errorMessage = '';
      try {
        const token = localStorage.getItem('authToken');
        const response = await axios.get('http://127.0.0.1:5000/parking_lots', {
          headers: token ? { 'Authorization': `Bearer ${token}` } : {}
        });
        this.parkingLots = response.data;
      } catch (error) {
        this.errorMessage = 'Failed to load parking lots. Please try again later.';
        console.error("Error fetching parking lots:", error);
      } finally {
        this.isLoading = false;
      }
    },
    goToBookingPage(lotId) {
      this.$router.push(`/user/booking/${lotId}`);
    }
  },
  mounted() {
    this.fetchParkingLots();
  }
};
</script>

<style scoped>
.parking-lot-card {
  border: 1px solid #e9ecef;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.05);
  border-radius: 0.75rem;
  transition: transform 0.3s ease, box-shadow 0.3s ease;
}

.parking-lot-card:hover {
  transform: translateY(-5px);
  box-shadow: 0 8px 20px rgba(0, 0, 0, 0.1);
}

.card-img-top {
  height: 200px;
  object-fit: cover;
}

.input-group .form-control {
  box-shadow: none;
}
.input-group .form-control:focus {
  border-color: #dee2e6;
}
</style>