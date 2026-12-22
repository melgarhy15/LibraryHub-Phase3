(function () {
  function setError(field, message) {
    if (!field) return;
    field.setCustomValidity(message || "");
  }

  function validatePasswordMatch(password, confirmation) {
    if (!password || !confirmation) return true;
    const mismatch = password.value !== confirmation.value;
    setError(confirmation, mismatch ? "Passwords do not match." : "");
    return !mismatch;
  }

  async function validateUniqueField(field, fieldType, endpointUrl) {
    if (!field || !endpointUrl) return true;

    const value = field.value.trim();
    setError(field, "");

    if (!value) return true;

    // لو فيه فشل في قواعد HTML5 الأساسية الأول، سيب المتصفح يعرضها
    if (!field.checkValidity()) {
      return false;
    }

    const url = `${endpointUrl}?field=${encodeURIComponent(fieldType)}&value=${encodeURIComponent(value)}`;

    try {
      const response = await fetch(url, {
        headers: { "X-Requested-With": "XMLHttpRequest" },
      });
      if (!response.ok) return true;

      const data = await response.json();
      const isTaken = Boolean(data.taken);
      setError(
        field,
        isTaken ? `This ${fieldType} is already registered.` : ""
      );
      return !isTaken;
    } catch {
      // في حالة انقطاع الشبكة لا نعلق الفورم على خطأ وهمي
      return true;
    }
  }

  function trimTextFields(form, requiredSelector = null) {
    if (!form) return true;
    const fields = form.querySelectorAll(
      'input[type="text"], input[type="email"], textarea'
    );
    let valid = true;

    fields.forEach((field) => {
      field.value = field.value.trim();
      const isRequired = requiredSelector
        ? field.matches(requiredSelector)
        : field.hasAttribute("required");
      if (isRequired && !field.value) {
        valid = false;
      }
    });

    return valid;
  }

  document.addEventListener("DOMContentLoaded", () => {
    const endpoint =
      document.body.dataset.availabilityUrl ||
      "/accounts/api/check-availability/";

    const usernameField = document.querySelector("#id_username");
    const emailField = document.querySelector("#id_email");
    const passwordField = document.querySelector("#id_password1");
    const confirmField = document.querySelector("#id_password2");

    if (usernameField) {
      usernameField.addEventListener("input", () => {
        validateUniqueField(usernameField, "username", endpoint);
      });
    }

    if (emailField) {
      emailField.addEventListener("input", () => {
        validateUniqueField(emailField, "email", endpoint);
      });
    }

    if (passwordField && confirmField) {
      const syncPasswords = () =>
        validatePasswordMatch(passwordField, confirmField);
      passwordField.addEventListener("input", syncPasswords);
      confirmField.addEventListener("input", syncPasswords);
    }

    document.querySelectorAll("form").forEach((form) => {
      form.addEventListener("submit", async (event) => {
        trimTextFields(form);

        if (passwordField && confirmField && form.contains(confirmField)) {
          validatePasswordMatch(passwordField, confirmField);
        }

        if (usernameField && form.contains(usernameField)) {
          await validateUniqueField(usernameField, "username", endpoint);
        }

        if (emailField && form.contains(emailField)) {
          await validateUniqueField(emailField, "email", endpoint);
        }

        if (!form.checkValidity()) {
          event.preventDefault();
          form.reportValidity();
        }
      });
    });
  });

  window.LibraryValidation = {
    validatePasswordMatch,
    validateUniqueField,
    trimTextFields,
  };
})();
