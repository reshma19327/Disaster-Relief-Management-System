<script>
   function toggleForm(formId) {
            var form = document.getElementById(formId);
            form.style.display = form.style.display === "none" ? "block" : "none";
        }

        // Handle sign-in
        function handleSignIn(event) {
            event.preventDefault();
            // Add sign-in logic here (e.g., validate user credentials)
            alert("Sign-in functionality not implemented yet.");
        }

        // Handle registration
        function handleRegister(event) {
            event.preventDefault();
            // Add registration logic here (e.g., save user data)
            alert("Registration functionality not implemented yet.");
        }

        // Handle notifying admin about a disaster site
        function handleNotifyAdmin(event) {
            event.preventDefault();
            // Add logic to notify admin about the disaster site
            alert("Notify Admin functionality not implemented yet.");
        }

        // Handle adding a disaster site
        function handleAddDisaster(event) {
            event.preventDefault();
            // Add logic to add disaster site (e.g., save to database)
            alert("Add Disaster Site functionality not implemented yet.");
        }

        // Handle donation form submission
        function handleDonation(event) {
            event.preventDefault();
            var amount = document.getElementById('amount').value;
            // Add logic to process the donation (e.g., save to database)
            document.getElementById('donation-message').innerText = "Thank you for your donation of $" + amount + "!";
            document.getElementById('donation-form').reset(); // Reset the form
        }

        // Handle contact form submission
        function handleContact(event) {
            event.preventDefault();
            // Add logic to send contact message (e.g., save to database or send email)
            document.getElementById('contact-message').innerText = "Thank you for your message! We will get back to you soon.";
            document.getElementById('contactForm').reset(); // Reset the form
        }

        // Example of adding a marker to the map (for demonstration purposes)
        function addMarker(lat, lng, title) {
            var marker = L.marker([lat, lng]).addTo(map);
            marker.bindPopup(title).openPopup();
        }

        // Example usage of adding a marker
        addMarker(51.505, -0.09, "Example Disaster Site");
    </script>