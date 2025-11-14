  "use strict";

  function show_toast(message) {
    const toastEl = document.getElementById('myToast');
    const toastBody = document.getElementById('myToast-body');

    const toast = bootstrap.Toast.getOrCreateInstance(toastEl, {
      delay: 3000,
    })
    toastBody.innerText = message
    toast.show();
  }

  function update_uspd() {
      const xhr = new XMLHttpRequest();
      xhr.open("GET", "/");
      xhr.setRequestHeader("Content-Type", "application/json; charset=UTF-8");
      xhr.onload = () => {
        if (xhr.status === 200) {
          location.reload();

        } else {
          console.log(`Failed to update USPD parameters`);
        }
      };
      xhr.send();
  }
