import "../scss/styles.scss";

import * as bootstrap from "bootstrap";

const toasts = document.querySelectorAll(".custom-toast");

toasts.forEach((toast) => {
  if (toast) {
    setTimeout(() => {
      toast.remove();
    }, 2000);
  }
});
