// Client-side validation for auth forms
function isAlphaOnly(str) {
  return /^[A-Za-z]+$/.test(str);
}

function setupSignupValidation() {
  const username = document.querySelector('input[name="username"]');
  const submit = document.querySelector('.btn-primary');
  const feedback = document.createElement('div');
  feedback.style.fontSize = '13px';
  feedback.style.marginTop = '8px';
  username.parentNode.insertBefore(feedback, username.nextSibling);

  function validate() {
    const val = username.value.trim();
    if (!val) {
      feedback.textContent = '';
      submit.disabled = false;
      submit.style.opacity = '';
      return;
    }
    if (!isAlphaOnly(val)) {
      feedback.textContent = 'Username must contain letters only (A–Z).';
      feedback.style.color = '#b91c1c';
      submit.disabled = true;
      submit.style.opacity = '0.6';
    } else {
      feedback.textContent = '';
      submit.disabled = false;
      submit.style.opacity = '';
    }
  }

  username.addEventListener('input', validate);

  // Password validation
  const password = document.querySelector('input[name="password"]');
  const confirm = document.querySelector('input[name="confirm"]');
  if (password && confirm) {
    const passFeedback = document.createElement('div');
    passFeedback.style.fontSize = '13px';
    passFeedback.style.marginTop = '8px';
    confirm.parentNode.insertBefore(passFeedback, confirm.nextSibling);

    function isStrong(pw) {
      return /^(?=.*[a-z])(?=.*[A-Z])(?=.*\d).{8,}$/.test(pw);
    }

    function validatePassword() {
      const pw = password.value || '';
      const cf = confirm.value || '';
      if (!pw && !cf) {
        passFeedback.textContent = '';
        submit.disabled = false;
        submit.style.opacity = '';
        return;
      }

      if (!isStrong(pw)) {
        passFeedback.textContent = 'Password must be at least 8 chars and include uppercase, lowercase, and a number.';
        passFeedback.style.color = '#b91c1c';
        submit.disabled = true;
        submit.style.opacity = '0.6';
        return;
      }

      if (pw !== cf) {
        passFeedback.textContent = 'Passwords do not match';
        passFeedback.style.color = '#b91c1c';
        submit.disabled = true;
        submit.style.opacity = '0.6';
        return;
      }

      passFeedback.textContent = '';
      submit.disabled = false;
      submit.style.opacity = '';
    }

    password.addEventListener('input', validatePassword);
    confirm.addEventListener('input', validatePassword);
    window.addEventListener('load', validatePassword);
  }
  window.addEventListener('load', validate);
}


// Auto-run for signup page
if (document.readyState !== 'loading') {
  if (document.querySelector('input[name="confirm"]')) {
    setupSignupValidation();
  }
} else {
  document.addEventListener('DOMContentLoaded', function() {
    if (document.querySelector('input[name="confirm"]')) {
      setupSignupValidation();
    }
  });
}