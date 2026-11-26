npm create vite@latest taxi-booking -- --template react

cd taxi-booking

npm install

npm install react-router-dom

npm run dev

taxi-booking/
│
├── public/
│
├── src/
│   ├── components/
│   │   ├── Navbar.jsx
│   │   └── Footer.jsx
│   │
│   ├── pages/
│   │   ├── Home.jsx
│   │   ├── About.jsx
│   │   ├── Services.jsx
│   │   ├── Contact.jsx
│   │   └── Booking.jsx
│   │
│   ├── App.jsx
│   ├── App.css
│   ├── index.css
│   └── main.jsx
│
├── package.json
└── index.html

Create a modern taxi ride booking homepage
using React functional components.

Include:
- Navigation menu
- Taxi booking brand logo
- Hero section with a heading
- Book Your Ride button
- Short introduction to taxi services
- Featured services
- Footer with contact information

Use responsive CSS and React Router navigation.


import { Link } from "react-router-dom";

function Home() {
  return (
    <div className="home">

      <section className="hero">
        <div className="hero-content">

          <h1>Your Ride, Your Way</h1>

          <p>
            Book safe, comfortable and affordable
            taxi rides whenever you need them.
          </p>

          <Link to="/booking" className="primary-btn">
            Book Your Ride
          </Link>

        </div>
      </section>

      <section className="intro">
        <h2>Welcome to RideEasy</h2>

        <p>
          RideEasy provides reliable transportation
          services for city travel, airport transfers,
          business trips and outstation journeys.
        </p>
      </section>

      <section className="home-services">
        <h2>Our Services</h2>

        <div className="service-grid">

          <div className="service-card">
            <h3>City Rides</h3>
            <p>Convenient daily transportation.</p>
          </div>

          <div className="service-card">
            <h3>Airport Transfers</h3>
            <p>Comfortable airport pickup and drop.</p>
          </div>

          <div className="service-card">
            <h3>Outstation Trips</h3>
            <p>Long-distance travel made easy.</p>
          </div>

        </div>

        <Link to="/services" className="text-link">
          Explore All Services →
        </Link>
      </section>

    </div>
  );
}

export default Home;

Create a reusable responsive Navbar component
using React Router DOM.

Add navigation links for:
Home, About Us, Services, Contact Us and Book a Ride.

Highlight the active page.
Use a mobile-friendly navigation layout.


import { NavLink } from "react-router-dom";

function Navbar() {
  return (
    <nav className="navbar">

      <div className="logo">
        🚕 RideEasy
      </div>

      <div className="nav-links">

        <NavLink to="/">Home</NavLink>

        <NavLink to="/about">About Us</NavLink>

        <NavLink to="/services">Services</NavLink>

        <NavLink to="/contact">Contact Us</NavLink>

        <NavLink to="/booking" className="nav-book">
          Book a Ride
        </NavLink>

      </div>

    </nav>
  );
}

export default Navbar;

Create an About Us page for a taxi booking application.
Include company introduction, mission, vision,
customer safety, reliable drivers and service quality.
Use React and responsive CSS.


function About() {
  return (
    <section className="page-section">
      <h1>About RideEasy</h1>

      <p>
        RideEasy is a modern taxi booking platform
        designed to make transportation simple,
        convenient and reliable.
      </p>

      <h2>Our Mission</h2>
      <p>
        To provide safe, affordable and comfortable
        transportation services for every customer.
      </p>

      <h2>Our Vision</h2>
      <p>
        To become a trusted transportation platform
        by delivering excellent customer experiences.
      </p>

      <h2>Why Choose Us?</h2>

      <ul>
        <li>Convenient ride booking</li>
        <li>Professional driver network</li>
        <li>Comfortable vehicles</li>
        <li>Multiple transportation services</li>
        <li>Customer-focused support</li>
      </ul>
    </section>
  );
}

export default About;

Create a Services page for a taxi booking website.
Display City Rides, Airport Transfers,
Outstation Trips and Corporate Rides.
Show descriptions and Book Now buttons.
Use React Router links to the booking page.


import { Link } from "react-router-dom";

const services = [
  {
    id: 1,
    name: "City Rides",
    description: "Convenient transportation within the city."
  },
  {
    id: 2,
    name: "Airport Transfers",
    description: "Reliable airport pickup and drop services."
  },
  {
    id: 3,
    name: "Outstation Trips",
    description: "Comfortable long-distance journeys."
  },
  {
    id: 4,
    name: "Corporate Rides",
    description: "Professional transportation for business."
  }
];

function Services() {
  return (
    <section className="page-section">
      <h1>Our Taxi Services</h1>

      <div className="service-grid">

        {services.map((service) => (
          <div className="service-card" key={service.id}>

            <h2>{service.name}</h2>

            <p>{service.description}</p>

            <Link
              to="/booking"
              state={{ service: service.name }}
              className="primary-btn"
            >
              Book Now
            </Link>

          </div>
        ))}

      </div>
    </section>
  );
}

export default Services;

Create a Contact Us page for a taxi booking website.
Include name, email, phone and message fields.
Add a contact information section and basic form validation.
Use React functional components.


import { useState } from "react";

function Contact() {
  const [form, setForm] = useState({
    name: "",
    email: "",
    phone: "",
    message: ""
  });

  const [status, setStatus] = useState("");

  function handleChange(event) {
    setForm({
      ...form,
      [event.target.name]: event.target.value
    });
  }

  function handleSubmit(event) {
    event.preventDefault();

    if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(form.email)) {
      setStatus("Please enter a valid email address.");
      return;
    }

    if (!/^\+?[0-9\s-]{10,15}$/.test(form.phone)) {
      setStatus("Please enter a valid phone number.");
      return;
    }

    setStatus("Thank you! Your message has been received.");

    setForm({
      name: "",
      email: "",
      phone: "",
      message: ""
    });
  }

  return (
    <section className="page-section">

      <h1>Contact Us</h1>

      <p>We would love to hear from you.</p>

      <div className="contact-info">
        <p>Email: support@rideeasy.example</p>
        <p>Phone: +91 9876543210</p>
        <p>Location: Srinagar, Jammu and Kashmir</p>
      </div>

      <form className="booking-form" onSubmit={handleSubmit}>

        <input
          name="name"
          placeholder="Your Name"
          value={form.name}
          onChange={handleChange}
          required
        />

        <input
          name="email"
          type="email"
          placeholder="Your Email"
          value={form.email}
          onChange={handleChange}
          required
        />

        <input
          name="phone"
          type="tel"
          placeholder="Phone Number"
          value={form.phone}
          onChange={handleChange}
          required
        />

        <textarea
          name="message"
          placeholder="Your Message"
          value={form.message}
          onChange={handleChange}
          required
          minLength={10}
        />

        <button type="submit">Send Message</button>

        <p role="status">{status}</p>

      </form>

    </section>
  );
}

export default Contact;

Create a React taxi ride booking page.

Include:
- Customer name
- Phone number
- Service selection
- Pickup location
- Destination
- Travel date
- Travel time
- Number of passengers
- Vehicle selection

Implement form validation.
Check required fields, phone number,
pickup and destination, and date.
Display a booking confirmation after submission.
Use React useState.


import { useState } from "react";
import { useLocation } from "react-router-dom";

function Booking() {
  const location = useLocation();

  const [form, setForm] = useState({
    name: "",
    phone: "",
    service: location.state?.service || "City Rides",
    pickup: "",
    destination: "",
    date: "",
    time: "",
    passengers: "1",
    vehicle: "Sedan"
  });

  const [errors, setErrors] = useState({});
  const [confirmation, setConfirmation] = useState("");

  function handleChange(event) {
    const { name, value } = event.target;

    setForm((previous) => ({
      ...previous,
      [name]: value
    }));

    setErrors((previous) => ({
      ...previous,
      [name]: ""
    }));

    setConfirmation("");
  }

  function validateForm() {
    const newErrors = {};

    if (!form.name.trim()) {
      newErrors.name = "Please enter your name.";
    }

    if (!/^\+?[0-9\s-]{10,15}$/.test(form.phone)) {
      newErrors.phone = "Enter a valid phone number.";
    }

    if (!form.service) {
      newErrors.service = "Please select a service.";
    }

    if (!form.pickup.trim()) {
      newErrors.pickup = "Enter your pickup location.";
    }

    if (!form.destination.trim()) {
      newErrors.destination = "Enter your destination.";
    }

    if (
      form.pickup.trim().toLowerCase() ===
      form.destination.trim().toLowerCase()
    ) {
      newErrors.destination =
        "Pickup and destination must be different.";
    }

    if (!form.date) {
      newErrors.date = "Please select a travel date.";
    } else {
      const today = new Date();
      today.setHours(0, 0, 0, 0);

      const selectedDate = new Date(form.date + "T00:00:00");

      if (selectedDate < today) {
        newErrors.date = "Travel date cannot be in the past.";
      }
    }

    if (!form.time) {
      newErrors.time = "Please select a pickup time.";
    }

    if (!form.passengers || Number(form.passengers) < 1 ||
        Number(form.passengers) > 8) {
      newErrors.passengers = "Select 1 to 8 passengers.";
    }

    return newErrors;
  }

  function handleSubmit(event) {
    event.preventDefault();

    const validationErrors = validateForm();

    setErrors(validationErrors);

    if (Object.keys(validationErrors).length > 0) {
      setConfirmation("");
      return;
    }

    const bookingId =
      "RE" + Date.now().toString().slice(-8);

    setConfirmation(
      `Booking request submitted successfully! Reference: ${bookingId}`
    );

    console.log("Booking Details:", {
      bookingId,
      ...form
    });
  }

  return (
    <section className="page-section">

      <h1>Book Your Ride</h1>

      <p>Complete the form to request your taxi.</p>

      <form
        className="booking-form"
        onSubmit={handleSubmit}
        noValidate
      >

        <label>Customer Name</label>

        <input
          name="name"
          value={form.name}
          onChange={handleChange}
          placeholder="Enter your full name"
        />

        {errors.name && <p className="error">{errors.name}</p>}

        <label>Phone Number</label>

        <input
          name="phone"
          type="tel"
          value={form.phone}
          onChange={handleChange}
          placeholder="Enter phone number"
        />

        {errors.phone && <p className="error">{errors.phone}</p>}

        <label>Service Type</label>

        <select
          name="service"
          value={form.service}
          onChange={handleChange}
        >
          <option>City Rides</option>
          <option>Airport Transfers</option>
          <option>Outstation Trips</option>
          <option>Corporate Rides</option>
        </select>

        {errors.service && <p className="error">{errors.service}</p>}

        <label>Pickup Location</label>

        <input
          name="pickup"
          value={form.pickup}
          onChange={handleChange}
          placeholder="Enter pickup location"
        />

        {errors.pickup && <p className="error">{errors.pickup}</p>}

        <label>Destination</label>

        <input
          name="destination"
          value={form.destination}
          onChange={handleChange}
          placeholder="Enter destination"
        />

        {errors.destination &&
          <p className="error">{errors.destination}</p>}

        <label>Travel Date</label>

        <input
          type="date"
          name="date"
          min={new Date().toLocaleDateString("en-CA")}
          value={form.date}
          onChange={handleChange}
        />

        {errors.date && <p className="error">{errors.date}</p>}

        <label>Travel Time</label>

        <input
          type="time"
          name="time"
          value={form.time}
          onChange={handleChange}
        />

        {errors.time && <p className="error">{errors.time}</p>}

        <label>Number of Passengers</label>

        <select
          name="passengers"
          value={form.passengers}
          onChange={handleChange}
        >
          {[1, 2, 3, 4, 5, 6, 7, 8].map(number => (
            <option key={number} value={number}>
              {number}
            </option>
          ))}
        </select>

        {errors.passengers &&
          <p className="error">{errors.passengers}</p>}

        <label>Vehicle Type</label>

        <select
          name="vehicle"
          value={form.vehicle}
          onChange={handleChange}
        >
          <option>Sedan</option>
          <option>SUV</option>
          <option>Hatchback</option>
          <option>Luxury Car</option>
        </select>

        <button type="submit">
          Confirm Booking Request
        </button>

        {confirmation && (
          <p className="success" role="status">
            {confirmation}
          </p>
        )}

      </form>

    </section>
  );
}

export default Booking;


import { Link } from "react-router-dom";

function Footer() {
  return (
    <footer className="footer">

      <h3>🚕 RideEasy</h3>

      <p>Your journey, our responsibility.</p>

      <div className="footer-links">
        <Link to="/">Home</Link>
        <Link to="/about">About</Link>
        <Link to="/services">Services</Link>
        <Link to="/contact">Contact</Link>
        <Link to="/booking">Book a Ride</Link>
      </div>

      <p>
        © 2026 RideEasy. All rights reserved.
      </p>

    </footer>
  );
}

export default Footer;


import { BrowserRouter, Routes, Route } from "react-router-dom";

import Navbar from "./components/Navbar";
import Footer from "./components/Footer";

import Home from "./pages/Home";
import About from "./pages/About";
import Services from "./pages/Services";
import Contact from "./pages/Contact";
import Booking from "./pages/Booking";

import "./App.css";

function App() {
  return (
    <BrowserRouter>

      <Navbar />

      <main className="main-content">
        <Routes>

          <Route path="/" element={<Home />} />

          <Route path="/about" element={<About />} />

          <Route path="/services" element={<Services />} />

          <Route path="/contact" element={<Contact />} />

          <Route path="/booking" element={<Booking />} />

        </Routes>
      </main>

      <Footer />

    </BrowserRouter>
  );
}

export default App;

             RideEasy Website
                    |
        ---------------------------
        |           |             |
       Home       About        Services
        |           |             |
        |           |       ----------------
        |           |       |      |       |
        |           |      City  Airport Outstation
        |           |       |      |       |
        --------------------|------|-------|
                           |
                      Book a Ride
                           |
                    Booking Form
                           |
                    Form Validation
                           |
                   Booking Confirmation
                           |
                        Contact


* {
  box-sizing: border-box;
}

body {
  margin: 0;
  font-family: Arial, sans-serif;
  background: #f5f7fa;
  color: #263238;
}

.navbar {
  background: #172b4d;
  color: white;
  padding: 18px 5%;
  display: flex;
  align-items: center;
  justify-content: space-between;
  flex-wrap: wrap;
  gap: 15px;
}

.logo {
  font-size: 25px;
  font-weight: bold;
}

.nav-links {
  display: flex;
  flex-wrap: wrap;
  gap: 20px;
}

.nav-links a,
.footer-links a {
  color: white;
  text-decoration: none;
}

.nav-links a.active {
  color: #ffbd59;
  font-weight: bold;
}

.nav-book {
  background: #ffbd59;
  color: #172b4d !important;
  padding: 10px 15px;
  border-radius: 6px;
}

.main-content {
  min-height: 65vh;
}

.hero {
  min-height: 400px;
  background:
    linear-gradient(
      rgba(10, 25, 45, 0.72),
      rgba(10, 25, 45, 0.72)
    ),
    url("https://images.unsplash.com/photo-1449965408869-eaa3f722e40d?w=1400")
    center/cover;
  display: flex;
  align-items: center;
  padding: 50px 8%;
  color: white;
}

.hero-content {
  max-width: 600px;
}

.hero h1 {
  font-size: 48px;
}

.hero p {
  font-size: 19px;
  line-height: 1.6;
}

.primary-btn {
  display: inline-block;
  background: #ffbd59;
  color: #172b4d;
  padding: 13px 20px;
  text-decoration: none;
  border-radius: 7px;
  font-weight: bold;
}

.page-section,
.intro,
.home-services {
  max-width: 1100px;
  margin: auto;
  padding: 40px 20px;
}

.service-grid {
  display: grid;
  grid-template-columns:
    repeat(auto-fit, minmax(220px, 1fr));
  gap: 20px;
  margin: 25px 0;
}

.service-card {
  background: white;
  padding: 25px;
  border-radius: 12px;
  box-shadow: 0 3px 12px rgba(0,0,0,0.07);
}

.service-card h2 {
  color: #172b4d;
}

.booking-form {
  background: white;
  padding: 25px;
  max-width: 650px;
  margin: 25px auto;
  display: grid;
  gap: 12px;
  border-radius: 12px;
  box-shadow: 0 3px 12px rgba(0,0,0,0.08);
}

.booking-form input,
.booking-form textarea,
.booking-form select {
  width: 100%;
  padding: 13px;
  border: 1px solid #ccd3dd;
  border-radius: 6px;
  font: inherit;
}

.booking-form textarea {
  min-height: 110px;
}

button {
  padding: 13px;
  background: #172b4d;
  color: white;
  border: none;
  border-radius: 6px;
  cursor: pointer;
  font-size: 15px;
}

button:hover {
  background: #294b7c;
}

.error {
  color: #c62828;
  font-size: 13px;
  margin: 0;
}

.success {
  color: #16803c;
  background: #e8f5e9;
  padding: 12px;
  border-radius: 6px;
}

.contact-info {
  background: white;
  padding: 20px;
  border-radius: 8px;
}

.footer {
  background: #172b4d;
  color: white;
  text-align: center;
  padding: 30px 15px;
  margin-top: 40px;
}

.footer-links {
  display: flex;
  flex-wrap: wrap;
  justify-content: center;
  gap: 20px;
  margin: 20px 0;
}

.text-link {
  color: #172b4d;
  font-weight: bold;
}

@media (max-width: 650px) {
  .navbar {
    flex-direction: column;
  }

  .nav-links {
    justify-content: center;
    gap: 12px;
  }

  .hero h1 {
    font-size: 32px;
  }

  .hero {
    min-height: 330px;
  }
}


import React from "react";
import ReactDOM from "react-dom/client";

import App from "./App";
import "./index.css";

ReactDOM.createRoot(
  document.getElementById("root")
).render(
  <React.StrictMode>
    <App />
  </React.StrictMode>
);



html {
  min-width: 320px;
  scroll-behavior: smooth;
}

body {
  min-width: 320px;
}

input:focus,
textarea:focus,
select:focus {
  outline: 2px solid #ffbd59;
  outline-offset: 2px;
}

a:focus-visible,
button:focus-visible {
  outline: 2px solid #ffbd59;
  outline-offset: 3px;
}

npm run dev

Improve the taxi booking website UI.
Use a professional taxi service theme,
responsive navigation and modern service cards.
Review the React booking form.
Check all required fields, validate phone numbers,
prevent past travel dates and show field-level errors.
Review all React Router routes.
Ensure Home, About, Services, Contact and Booking
pages are connected correctly.

Review my React taxi booking application.
Identify compilation errors, incorrect imports,
React warnings and broken navigation.
Suggest corrections.

git init

git add .

git commit -m "Create Taxi Booking React Frontend"

git branch -M main

git remote add origin https://github.com/YOUR_USERNAME/taxi-booking.git

git push -u origin main

