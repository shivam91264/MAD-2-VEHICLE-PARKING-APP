<template>
  <div class="payment-page-wrapper">
    <Navbar />

    <main class="payment-page">
      <!-- PAGE HEADER -->
      <header class="page-header">
        <div class="container">
          <div class="col-xl-10 mx-auto">
            <span class="checkout-badge mb-2">
              <i class="bi bi-shield-check"></i>
              Checkout
            </span>
            <h1 class="page-title">Secure Payment</h1>
            <p class="page-subtitle mb-0">
              Review your booking summary and enter your card details to confirm
              your spot.
            </p>
          </div>
        </div>
      </header>

      <!-- MAIN CONTENT -->
      <section class="page-content">
        <div class="container">
          <div class="col-xl-10 mx-auto">
            <div class="row g-4 align-items-start">
              <!-- RIGHT ON DESKTOP / TOP ON MOBILE: ORDER SUMMARY -->
              <div class="col-lg-5 order-1 order-lg-2">
                <div class="sidebar-sticky">
                  <div class="summary-card mb-4">
                    <!-- Navy Lot Banner -->
                    <div class="summary-banner">
                      <div class="summary-p-badge" aria-hidden="true">P</div>
                      <div class="summary-banner-text">
                        <span class="summary-eyebrow">Order Summary</span>
                        <h2 class="summary-lot-name mb-0">
                          {{ bookingDetails.location }}
                        </h2>
                      </div>
                    </div>

                    <!-- Receipt Rows -->
                    <div class="summary-body">
                      <div class="summary-row">
                        <span class="summary-label">
                          <i class="bi bi-car-front-fill"></i>
                          Vehicle No
                        </span>
                        <span class="plate-badge">
                          {{ bookingDetails.vehicleNumber }}
                        </span>
                      </div>

                      <div class="summary-row">
                        <span class="summary-label">
                          <i class="bi bi-clock"></i>
                          Duration
                        </span>
                        <span class="summary-value">
                          {{ bookingDetails.duration }}
                        </span>
                      </div>

                      <div class="summary-divider"></div>

                      <div class="total-box">
                        <div>
                          <span class="total-label">Total Amount</span>
                          <span class="total-sub d-block">
                            Includes parking charges
                          </span>
                        </div>
                        <span class="total-amount">
                          ₹{{ bookingDetails.totalCost.toFixed(2) }}
                        </span>
                      </div>
                    </div>
                  </div>

                  <!-- Static Info Card -->
                  <div class="info-card d-none d-lg-block">
                    <div class="d-flex align-items-center gap-2 mb-3">
                      <div class="info-icon-badge">
                        <i class="bi bi-info-circle"></i>
                      </div>
                      <h3 class="info-card-title mb-0">What happens next</h3>
                    </div>

                    <ul class="info-list list-unstyled mb-0">
                      <li>
                        <i class="bi bi-check-circle-fill"></i>
                        <span>
                          Your booking confirmation pops up right after payment
                          completes.
                        </span>
                      </li>
                      <li>
                        <i class="bi bi-check-circle-fill"></i>
                        <span>
                          You can view or manage your reservation anytime from
                          your dashboard.
                        </span>
                      </li>
                    </ul>
                  </div>
                </div>
              </div>

              <!-- LEFT ON DESKTOP / BELOW SUMMARY ON MOBILE: PAYMENT FORM -->
              <div class="col-lg-7 order-2 order-lg-1">
                <div class="form-card">
                  <div class="form-card-header">
                    <div class="d-flex align-items-start gap-3">
                      <div class="section-icon">
                        <i class="bi bi-credit-card-2-front"></i>
                      </div>
                      <div class="flex-grow-1">
                        <h2 class="section-title mb-1">Enter Card Details</h2>
                        <p class="section-desc mb-0">
                          All fields below are required to finish checkout.
                        </p>
                      </div>
                    </div>

                    <div class="accepted-cards" aria-label="Accepted card types">
                      <span class="card-chip">Visa</span>
                      <span class="card-chip">Mastercard</span>
                      <span class="card-chip">RuPay</span>
                    </div>
                  </div>

                  <form @submit.prevent="processPayment" class="form-card-body">
                    <div class="mb-3">
                      <label for="cardNumber" class="form-label field-label">
                        Card Number <span class="required-mark">*</span>
                      </label>
                      <div class="input-group custom-input-group">
                        <span class="input-group-text">
                          <i class="bi bi-credit-card-2-front"></i>
                        </span>
                        <input
                          type="text"
                          class="form-control field-input"
                          id="cardNumber"
                          placeholder="0000 0000 0000 0000"
                          required
                        />
                      </div>
                    </div>

                    <div class="mb-3">
                      <label for="cardName" class="form-label field-label">
                        Cardholder Name <span class="required-mark">*</span>
                      </label>
                      <div class="input-group custom-input-group">
                        <span class="input-group-text">
                          <i class="bi bi-person"></i>
                        </span>
                        <input
                          type="text"
                          class="form-control field-input"
                          id="cardName"
                          placeholder="e.g., Rohan Kumar"
                          required
                        />
                      </div>
                    </div>

                    <div class="row g-3 mb-4">
                      <div class="col-6">
                        <label for="expiryDate" class="form-label field-label">
                          Expiry Date <span class="required-mark">*</span>
                        </label>
                        <input
                          type="text"
                          class="form-control field-input"
                          id="expiryDate"
                          placeholder="MM / YY"
                          required
                        />
                      </div>

                      <div class="col-6">
                        <label for="cvv" class="form-label field-label">
                          CVV <span class="required-mark">*</span>
                        </label>
                        <input
                          type="text"
                          class="form-control field-input"
                          id="cvv"
                          placeholder="123"
                          required
                        />
                      </div>
                    </div>

                    <div class="submit-section">
                      <button
                        type="submit"
                        class="btn btn-pay w-100"
                        :disabled="isProcessing"
                      >
                        <template v-if="isProcessing">
                          <span
                            class="spinner-border spinner-border-sm me-2"
                            aria-hidden="true"
                          ></span>
                          <span>Processing payment...</span>
                        </template>
                        <template v-else>
                          <i class="bi bi-lock-fill me-2"></i>
                          <span>
                            Pay ₹{{ bookingDetails.totalCost.toFixed(2) }}
                          </span>
                        </template>
                      </button>

                      <p class="demo-note mb-0">
                        <i class="bi bi-info-circle"></i>
                        <span>
                          Demo checkout page — sample card details work and no
                          real money will be charged.
                        </span>
                      </p>
                    </div>
                  </form>
                </div>
              </div>
            </div>
          </div>
        </div>
      </section>
    </main>

    <!-- SUCCESS POPUP -->
    <div class="modal fade" id="paymentSuccessModal" tabindex="-1">
      <div class="modal-dialog modal-dialog-centered custom-modal-dialog">
        <div class="modal-content custom-modal-content">
          <div class="modal-body custom-modal-body text-center">
            <div class="success-circle mx-auto mb-3">
              <i class="bi bi-check2"></i>
            </div>

            <h3 class="modal-heading mb-2">Payment Successful!</h3>
            <p class="modal-subtext mb-4">
              Your parking spot has been confirmed. You can view all the details
              in your dashboard anytime.
            </p>

            <div class="modal-recap text-start mb-4">
              <div class="recap-row">
                <span class="recap-key">Parking Lot</span>
                <span class="recap-val">{{ bookingDetails.location }}</span>
              </div>
              <div class="recap-row">
                <span class="recap-key">Vehicle No</span>
                <span class="recap-val">{{ bookingDetails.vehicleNumber }}</span>
              </div>
              <div class="recap-row">
                <span class="recap-key">Duration</span>
                <span class="recap-val">{{ bookingDetails.duration }}</span>
              </div>
              <div class="recap-divider"></div>
              <div class="recap-row mb-0">
                <span class="recap-key fw-semibold">Amount Paid</span>
                <span class="recap-total">
                  ₹{{ bookingDetails.totalCost.toFixed(2) }}
                </span>
              </div>
            </div>

            <button
              type="button"
              class="btn btn-pay w-100"
              @click="goToDashboard"
            >
              <span>Go to Dashboard</span>
              <i class="bi bi-arrow-right ms-2"></i>
            </button>
          </div>
        </div>
      </div>
    </div>

    <Footer />
  </div>
</template>

<script>
import Navbar from '../components/Navbar.vue';
import Footer from '../components/Footer.vue';
import { Modal } from 'bootstrap';

export default {
  name: 'DummyPaymentPage',
  components: {
    Navbar,
    Footer
  },
  data() {
    return {
      isProcessing: false,
      successModal: null, 
      bookingDetails: {
        location: 'Airport T1 Parking',
        vehicleNumber: 'MH 12 XY 5678',
        duration: '3.0 Hours',
        totalCost: 240.00
      }
    };
  },
  mounted() {
    const modalEl = document.getElementById('paymentSuccessModal');
    if (modalEl) {
        this.successModal = new Modal(modalEl, {
            keyboard: false, 
            backdrop: 'static' 
        });
    }
  },
  methods: {
    processPayment() {
      this.isProcessing = true;
      console.log("Processing payment...");

      setTimeout(() => {
        this.isProcessing = false;
        console.log("Payment successful!");

        if (this.successModal) {
            this.successModal.show();
        }

      }, 2500); 
    },
    goToDashboard() {
        if (this.successModal) {
            this.successModal.hide();
        }
        this.$router.push('/user-profile');
    }
  }
};
</script>

<style scoped>
/* Shell & Design Tokens */
.payment-page-wrapper {
  min-height: 100vh;
  display: flex;
  flex-direction: column;
  background-color: #f8fafc;
}

.payment-page {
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
  --danger: #dc2626;
  --radius-card: 16px;
  --radius-input: 10px;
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

.checkout-badge {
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

.checkout-badge i {
  color: var(--brand-blue);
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

/* Main Content */
.page-content {
  padding: 2.25rem 0 4rem;
}

/* Payment Form Card */
.form-card {
  background-color: var(--bg-card);
  border: 1px solid var(--border-subtle);
  border-radius: var(--radius-card);
  box-shadow: var(--shadow-sm);
  overflow: hidden;
}

.form-card-header {
  padding: 1.6rem 1.85rem 1.35rem;
  border-bottom: 1px solid var(--border-subtle);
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
  font-size: 1.15rem;
}

.section-title {
  font-size: 1.08rem;
  font-weight: 700;
  color: var(--brand-navy);
}

.section-desc {
  font-size: 0.88rem;
  color: var(--text-secondary);
  line-height: 1.45;
}

.accepted-cards {
  display: flex;
  flex-wrap: wrap;
  gap: 0.5rem;
  margin-top: 1.1rem;
  padding-left: 56px;
}

.card-chip {
  display: inline-flex;
  align-items: center;
  font-size: 0.72rem;
  font-weight: 700;
  letter-spacing: 0.03em;
  color: #475569;
  background-color: #f8fafc;
  border: 1px solid var(--border-subtle);
  border-radius: 6px;
  padding: 0.22rem 0.6rem;
}

.form-card-body {
  padding: 1.65rem 1.85rem 1.85rem;
}

/* Form Fields */
.field-label {
  font-size: 0.875rem;
  font-weight: 600;
  color: var(--text-primary);
  margin-bottom: 0.45rem;
}

.required-mark {
  color: var(--danger);
}

.field-input {
  min-height: 46px;
  font-size: 0.95rem;
  color: var(--text-primary);
  background-color: #ffffff;
  border: 1px solid #cbd5e1;
  border-radius: var(--radius-input);
  padding: 0.6rem 0.9rem;
  transition: border-color 0.15s ease, box-shadow 0.15s ease;
}

.field-input::placeholder {
  color: #94a3b8;
}

.field-input:focus {
  border-color: var(--brand-blue);
  box-shadow: 0 0 0 3px rgba(37, 99, 235, 0.14);
  outline: none;
}

.custom-input-group .input-group-text {
  background-color: #f8fafc;
  border: 1px solid #cbd5e1;
  color: var(--text-secondary);
  border-radius: var(--radius-input);
  padding: 0.5rem 0.85rem;
}

.custom-input-group:focus-within .input-group-text {
  border-color: var(--brand-blue);
  color: var(--brand-blue);
}

.custom-input-group .field-input:focus {
  position: relative;
  z-index: 2;
}

/* Submit Section */
.submit-section {
  padding-top: 1.25rem;
  border-top: 1px solid var(--border-subtle);
}

.btn-pay {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  min-height: 48px;
  padding: 0.65rem 1.5rem;
  font-size: 0.96rem;
  font-weight: 600;
  color: #ffffff;
  background-color: var(--brand-blue);
  border: 1px solid var(--brand-blue);
  border-radius: var(--radius-btn);
  box-shadow: 0 2px 6px rgba(37, 99, 235, 0.22);
  transition: background-color 0.15s ease, border-color 0.15s ease,
    box-shadow 0.15s ease;
}

.btn-pay:hover:not(:disabled) {
  background-color: var(--brand-blue-hover);
  border-color: var(--brand-blue-hover);
  color: #ffffff;
  box-shadow: 0 4px 10px rgba(37, 99, 235, 0.28);
}

.btn-pay:disabled {
  background-color: #93c5fd;
  border-color: #93c5fd;
  color: #ffffff;
  cursor: not-allowed;
  box-shadow: none;
}

.demo-note {
  display: flex;
  align-items: flex-start;
  justify-content: center;
  gap: 0.45rem;
  margin-top: 0.9rem;
  font-size: 0.8rem;
  line-height: 1.45;
  color: var(--text-secondary);
  text-align: center;
}

.demo-note i {
  font-size: 0.85rem;
  margin-top: 0.12rem;
  flex-shrink: 0;
}

/* Sticky Sidebar & Summary Card */
.sidebar-sticky {
  position: sticky;
  top: 1.5rem;
}

.summary-card {
  background-color: var(--bg-card);
  border: 1px solid var(--border-subtle);
  border-radius: var(--radius-card);
  box-shadow: var(--shadow-sm);
  overflow: hidden;
}

.summary-banner {
  display: flex;
  align-items: center;
  gap: 0.9rem;
  padding: 1.3rem 1.45rem;
  background:
    radial-gradient(circle at 90% 15%, rgba(37, 99, 235, 0.45), transparent 58%),
    linear-gradient(135deg, #172554 0%, #1e3a8a 100%);
}

.summary-p-badge {
  flex-shrink: 0;
  width: 42px;
  height: 42px;
  border-radius: 11px;
  background-color: rgba(255, 255, 255, 0.14);
  border: 1px solid rgba(255, 255, 255, 0.24);
  color: #ffffff;
  font-size: 1.15rem;
  font-weight: 700;
  display: flex;
  align-items: center;
  justify-content: center;
}

.summary-banner-text {
  min-width: 0;
}

.summary-eyebrow {
  display: block;
  font-size: 0.72rem;
  font-weight: 600;
  letter-spacing: 0.06em;
  text-transform: uppercase;
  color: #bfdbfe;
  margin-bottom: 0.15rem;
}

.summary-lot-name {
  font-size: 1.08rem;
  font-weight: 700;
  color: #ffffff;
  line-height: 1.3;
  word-break: break-word;
}

.summary-body {
  padding: 1.35rem 1.45rem 1.45rem;
}

.summary-row {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 1rem;
  padding: 0.65rem 0;
}

.summary-label {
  display: inline-flex;
  align-items: center;
  gap: 0.5rem;
  font-size: 0.88rem;
  color: var(--text-secondary);
}

.summary-label i {
  color: var(--brand-blue);
  font-size: 0.92rem;
}

.summary-value {
  font-size: 0.92rem;
  font-weight: 600;
  color: var(--brand-navy);
  text-align: right;
}

.plate-badge {
  display: inline-block;
  font-size: 0.84rem;
  font-weight: 700;
  letter-spacing: 0.04em;
  text-transform: uppercase;
  color: var(--brand-navy);
  background-color: #f8fafc;
  border: 1.5px solid #cbd5e1;
  border-radius: 7px;
  padding: 0.18rem 0.55rem;
  white-space: nowrap;
}

.summary-divider {
  border-top: 1px dashed #cbd5e1;
  margin: 0.85rem 0 1.05rem;
}

.total-box {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 1rem;
  background-color: var(--brand-blue-soft);
  border: 1px solid #bfdbfe;
  border-radius: 12px;
  padding: 0.95rem 1.05rem;
}

.total-label {
  font-size: 0.9rem;
  font-weight: 700;
  color: var(--brand-navy);
}

.total-sub {
  font-size: 0.76rem;
  color: #475569;
}

.total-amount {
  font-size: 1.45rem;
  font-weight: 700;
  letter-spacing: -0.02em;
  color: var(--brand-blue);
  white-space: nowrap;
}

/* Info Card */
.info-card {
  background-color: var(--bg-card);
  border: 1px solid var(--border-subtle);
  border-radius: var(--radius-card);
  padding: 1.35rem 1.45rem;
  box-shadow: var(--shadow-sm);
}

.info-icon-badge {
  width: 32px;
  height: 32px;
  border-radius: 8px;
  background-color: var(--brand-blue-soft);
  color: var(--brand-blue);
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 0.95rem;
}

.info-card-title {
  font-size: 0.94rem;
  font-weight: 600;
  color: var(--brand-navy);
}

.info-list {
  display: flex;
  flex-direction: column;
  gap: 0.7rem;
}

.info-list li {
  display: flex;
  align-items: flex-start;
  gap: 0.6rem;
  font-size: 0.85rem;
  line-height: 1.5;
  color: #475569;
}

.info-list i {
  color: var(--success);
  font-size: 0.85rem;
  margin-top: 0.2rem;
  flex-shrink: 0;
}

/* Success Modal (preserves Bootstrap .modal.fade lifecycle) */
.custom-modal-dialog {
  max-width: 430px;
}

.custom-modal-content {
  border: 1px solid #e2e8f0;
  border-radius: 20px;
  box-shadow: 0 24px 48px rgba(15, 23, 42, 0.22);
  font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto,
    'Helvetica Neue', Arial, sans-serif;
  overflow: hidden;
}

.custom-modal-body {
  padding: 2rem 1.75rem 1.75rem;
}

.success-circle {
  width: 64px;
  height: 64px;
  border-radius: 50%;
  background-color: #f0fdf4;
  border: 1px solid #bbf7d0;
  color: #16a34a;
  font-size: 2.15rem;
  display: flex;
  align-items: center;
  justify-content: center;
}

.modal-heading {
  font-size: 1.35rem;
  font-weight: 700;
  color: #172554;
}

.modal-subtext {
  font-size: 0.92rem;
  line-height: 1.55;
  color: #64748b;
}

.modal-recap {
  background-color: #f8fafc;
  border: 1px solid #e2e8f0;
  border-radius: 12px;
  padding: 0.95rem 1.1rem;
}

.recap-row {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 1rem;
  font-size: 0.87rem;
  margin-bottom: 0.5rem;
}

.recap-key {
  color: #64748b;
}

.recap-val {
  color: #1e293b;
  font-weight: 600;
  text-align: right;
  word-break: break-word;
}

.recap-divider {
  border-top: 1px dashed #cbd5e1;
  margin: 0.65rem 0;
}

.recap-total {
  font-size: 1.08rem;
  font-weight: 700;
  color: #16a34a;
}

/* Modal button reuses shared primary palette since modal sits outside .payment-page */
.custom-modal-content .btn-pay {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  min-height: 46px;
  padding: 0.65rem 1.4rem;
  font-size: 0.94rem;
  font-weight: 600;
  color: #ffffff;
  background-color: #2563eb;
  border: 1px solid #2563eb;
  border-radius: 10px;
  box-shadow: 0 2px 6px rgba(37, 99, 235, 0.22);
}

.custom-modal-content .btn-pay:hover {
  background-color: #1d4ed8;
  border-color: #1d4ed8;
  color: #ffffff;
}

/* Responsive Adjustments */
@media (max-width: 991.98px) {
  .sidebar-sticky {
    position: static;
  }

  .summary-card {
    margin-bottom: 0 !important;
  }

  .page-content {
    padding: 1.75rem 0 3rem;
  }
}

@media (max-width: 575.98px) {
  .page-header {
    padding: 1.5rem 0 1.75rem;
  }

  .form-card-header {
    padding: 1.35rem 1.25rem 1.15rem;
  }

  .accepted-cards {
    padding-left: 0;
    margin-top: 0.9rem;
  }

  .form-card-body {
    padding: 1.35rem 1.25rem 1.45rem;
  }

  .summary-banner,
  .summary-body {
    padding-left: 1.25rem;
    padding-right: 1.25rem;
  }

  .total-amount {
    font-size: 1.3rem;
  }

  .custom-modal-body {
    padding: 1.65rem 1.25rem 1.4rem;
  }
}
</style>