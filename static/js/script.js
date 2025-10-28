document.addEventListener('DOMContentLoaded', function () {
    const signupForm = document.getElementById('signupForm');
    const otpForm = document.getElementById('otpForm');
    const otpModal = new bootstrap.Modal(document.getElementById('otpModal'));
    const otpSuccessModal = new bootstrap.Modal(document.getElementById('otpSuccessModal'));
    const messageModalElement = document.getElementById('messageModal');
    const spinner = document.querySelector('.loading-spinner');
    let isOtpSubmitting = false;

    if (messageModalElement) {
      const messageModal = new bootstrap.Modal(messageModalElement);
      messageModal.show();
    }

    signupForm.addEventListener('submit', async (e) => {
      e.preventDefault();
      spinner.style.display = 'block';

      const formData = new FormData(signupForm);

      try {
        const response = await fetch('/signup', {
          method: 'POST',
          body: formData
        });

        spinner.style.display = 'none';
        const result = await response.json();

        if (result.status === 'otp_sent') {
          otpSuccessModal.show();
          setTimeout(() => {
            otpSuccessModal.hide();
            otpModal.show();
          }, 2000);
        } else if (result.status === 'error') {
          alert('❌ ' + result.message);
        } else {
          alert('⚠️ Unexpected response.');
        }
      } catch {
        spinner.style.display = 'none';
        alert('⚠️ Could not send signup request.');
      }
    });

    otpForm.addEventListener('submit', async (e) => {
      e.preventDefault();
      if (isOtpSubmitting) return;
      isOtpSubmitting = true;
      spinner.style.display = 'block';

      const formData = new FormData(otpForm);

      try {
        const response = await fetch('/verify_otp', {
          method: 'POST',
          body: formData
        });

        spinner.style.display = 'none';
        const result = await response.json();

        if (result.status === 'success') {
          otpForm.reset();
          otpModal.hide();
          alert('🎉 OTP verified successfully. You are now signed up.');
          window.location.assign('/index');
        } else {
          alert('❌ ' + result.message);
          isOtpSubmitting = false;
        }
      } catch {
        spinner.style.display = 'none';
        alert('⚠️ Error during OTP verification.');
        isOtpSubmitting = false;
      }
    });

    const searchForm = document.querySelector('#search-form');
    const searchInput = document.querySelector('#search-input');

    if (searchForm) {
      searchForm.addEventListener('submit', function (e) {
        e.preventDefault();
        const query = searchInput.value.trim();
        if (!query) {
          alert("Please enter a search term.");
          return;
        }
        window.location.href = `/search?q=${encodeURIComponent(query)}`;
      });
    }

    // Splash screen logic
    const isCipherBrokerPage = window.location.pathname === '/index' || window.location.pathname === '/';
    const splashScreen = document.getElementById('splash-screen');
    const mainContent = document.getElementById('main-content');
    const hasShownSplash = sessionStorage.getItem('hasShownSplash');
    const referrer = document.referrer;
    const currentOrigin = window.location.origin;

    if (isCipherBrokerPage && !hasShownSplash && (!referrer || !referrer.startsWith(currentOrigin))) {
      // Show splash screen only on direct visit to homepage in a new session
      sessionStorage.setItem('hasShownSplash', 'true');
      let progress = 0;
      const interval = setInterval(() => {
        progress += 1;
        document.getElementById("progress-bar").style.width = progress + "%";
        document.getElementById("loading-text").innerText = "Initializing... " + progress + "%";

        if (progress >= 100) {
          clearInterval(interval);
          splashScreen.style.display = "none";
          mainContent.style.display = "block";
        }
      }, 30);
    } else {
      // Skip splash screen for internal navigation or non-homepage
      splashScreen.style.display = "none";
      mainContent.style.display = "block";
    }
  });