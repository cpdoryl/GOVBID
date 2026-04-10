# 🚀 NEXT 3 ACTIONS - START BUILDING SESSION 2

**Date**: April 10, 2026  
**Status**: Ready to build frontend  
**Estimated Time for These 3 Actions**: 2-3 hours  

---

## ✅ ACTION 1: Create React Frontend with Vite (45 minutes)

### What We're Doing
Creating a new React 18 + TypeScript + Vite project for the responsive web frontend.

### Commands to Run

```bash
# Navigate to project root
cd "c:\AI AGENT FOR EPC CONTRACT"

# Create React app with Vite
npm create vite@latest src/frontend -- --template react

# Navigate to frontend
cd src/frontend

# Install dependencies
npm install

# Install additional required packages
npm install -D @types/react @types/react-dom typescript

# Install routing
npm install react-router-dom

# Install state management
npm install @reduxjs/toolkit react-redux

# Install UI/Styling
npm install -D tailwindcss postcss autoprefixer
npx tailwindcss init -p

# Install API client
npm install axios

# Install forms
npm install react-hook-form

# Install charts
npm install recharts

# Install other utilities
npm install react-query zustand clsx date-fns
```

### Verify Installation
```bash
npm run dev
# Should start at http://localhost:5173
```

### Expected Output
```
  VITE v5.x.x  ready in 123 ms

  ➜  Local:   http://localhost:5173/
  ➜  press h to show help
```

### ✅ Success Criteria
- [ ] React app running at http://localhost:5173
- [ ] No error messages in console
- [ ] Can see Vite + React logo on page

---

## ✅ ACTION 2: Setup Project Structure & Tailwind (30 minutes)

### Create Folder Structure
```bash
# From src/frontend/
mkdir -p src/{components,pages,store,services,hooks,utils,styles,types}

# Create component subdirectories
mkdir -p src/components/{Auth,Dashboard,Tender,Bid,Organization,Common,Layout}
mkdir -p src/pages/{auth,dashboard,tenders,bids,organization}
```

### Configure Tailwind CSS

**File: `src/frontend/src/styles/globals.css`**
```css
@tailwind base;
@tailwind components;
@tailwind utilities;

@layer components {
  .btn-primary {
    @apply px-4 py-2 bg-blue-600 text-white rounded hover:bg-blue-700 font-medium;
  }
  
  .btn-secondary {
    @apply px-4 py-2 bg-gray-200 text-gray-800 rounded hover:bg-gray-300 font-medium;
  }

  .card {
    @apply bg-white rounded-lg shadow-md p-6;
  }

  .input-field {
    @apply w-full px-3 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500;
  }

  .table-cell {
    @apply px-6 py-3 text-sm text-gray-700;
  }
}
```

### Setup Redux Store

**File: `src/frontend/src/store/store.js`**
```javascript
import { configureStore } from '@reduxjs/toolkit';
import authReducer from './slices/authSlice';
import tenderReducer from './slices/tenderSlice';
import bidReducer from './slices/bidSlice';

export const store = configureStore({
  reducer: {
    auth: authReducer,
    tender: tenderReducer,
    bid: bidReducer,
  },
});

export default store;
```

**File: `src/frontend/src/store/slices/authSlice.js`**
```javascript
import { createSlice } from '@reduxjs/toolkit';

const initialState = {
  user: null,
  accessToken: null,
  refreshToken: null,
  loading: false,
  error: null,
};

const authSlice = createSlice({
  name: 'auth',
  initialState,
  reducers: {
    loginStart: (state) => {
      state.loading = true;
      state.error = null;
    },
    loginSuccess: (state, action) => {
      state.loading = false;
      state.user = action.payload.user;
      state.accessToken = action.payload.tokens.access_token;
      state.refreshToken = action.payload.tokens.refresh_token;
    },
    loginFailure: (state, action) => {
      state.loading = false;
      state.error = action.payload;
    },
    logout: (state) => {
      state.user = null;
      state.accessToken = null;
      state.refreshToken = null;
    },
  },
});

export const { loginStart, loginSuccess, loginFailure, logout } = authSlice.actions;
export default authSlice.reducer;
```

### Setup API Client

**File: `src/frontend/src/services/api.js`**
```javascript
import axios from 'axios';
import store from '../store/store';

const API_BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000/api/v1';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Add token to requests
api.interceptors.request.use(
  (config) => {
    const state = store.getState();
    const token = state.auth.accessToken;
    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }
    return config;
  },
  (error) => Promise.reject(error)
);

// Handle 401 responses
api.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response?.status === 401) {
      // Handle token refresh or redirect to login
      store.dispatch({ type: 'auth/logout' });
    }
    return Promise.reject(error);
  }
);

export default api;
```

### Setup Environment Variables

**File: `src/frontend/.env.local`**
```env
VITE_API_URL=http://localhost:8000/api/v1
VITE_APP_NAME=GovBid
VITE_APP_VERSION=1.0.0
```

### Update `vite.config.js`
```javascript
import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

export default defineConfig({
  plugins: [react()],
  server: {
    port: 3000,
    proxy: {
      '/api': {
        target: 'http://localhost:8000',
        changeOrigin: true,
      }
    }
  }
})
```

### ✅ Success Criteria
- [ ] Folder structure created
- [ ] Tailwind CSS working (styles applied)
- [ ] Redux store configured
- [ ] API client ready
- [ ] Environment variables set

---

## ✅ ACTION 3: Build Login & Authentication Pages (45 minutes)

### Create Login Page Component

**File: `src/frontend/src/pages/auth/LoginPage.jsx`**
```javascript
import { useState } from 'react';
import { useDispatch } from 'react-redux';
import { useNavigate, Link } from 'react-router-dom';
import { loginStart, loginSuccess, loginFailure } from '../../store/slices/authSlice';
import api from '../../services/api';

export default function LoginPage() {
  const [email, setEmail] = useState('');
  const [password, setPassword] = useState('');
  const [error, setError] = useState('');
  const [loading, setLoading] = useState(false);
  const dispatch = useDispatch();
  const navigate = useNavigate();

  const handleSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);
    dispatch(loginStart());

    try {
      const response = await api.post('/auth/login', { email, password });
      const { user, tokens } = response.data;

      dispatch(loginSuccess({ user, tokens }));
      localStorage.setItem('accessToken', tokens.access_token);
      localStorage.setItem('refreshToken', tokens.refresh_token);

      navigate('/dashboard');
    } catch (err) {
      const errorMsg = err.response?.data?.detail || 'Login failed';
      setError(errorMsg);
      dispatch(loginFailure(errorMsg));
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="min-h-screen flex items-center justify-center bg-gradient-to-br from-blue-600 to-blue-800">
      <div className="card w-full max-w-md">
        <h1 className="text-2xl font-bold mb-6 text-center">GovBid Login</h1>

        {error && (
          <div className="mb-4 p-4 bg-red-100 border border-red-400 text-red-700 rounded">
            {error}
          </div>
        )}

        <form onSubmit={handleSubmit} className="space-y-4">
          <div>
            <label className="block text-sm font-medium mb-1">Email</label>
            <input
              type="email"
              value={email}
              onChange={(e) => setEmail(e.target.value)}
              placeholder="user@example.com"
              className="input-field"
              required
            />
          </div>

          <div>
            <label className="block text-sm font-medium mb-1">Password</label>
            <input
              type="password"
              value={password}
              onChange={(e) => setPassword(e.target.value)}
              placeholder="••••••••"
              className="input-field"
              required
            />
          </div>

          <button
            type="submit"
            disabled={loading}
            className="btn-primary w-full"
          >
            {loading ? 'Logging in...' : 'Login'}
          </button>
        </form>

        <div className="mt-4 text-center text-sm">
          Don't have an account?{' '}
          <Link to="/signup" className="text-blue-600 hover:underline font-medium">
            Sign up
          </Link>
        </div>

        <div className="mt-2 text-center text-sm">
          <Link to="/forgot-password" className="text-gray-600 hover:underline">
            Forgot password?
          </Link>
        </div>
      </div>
    </div>
  );
}
```

### Create Sign Up Page Component

**File: `src/frontend/src/pages/auth/SignupPage.jsx`**
```javascript
import { useState } from 'react';
import { useDispatch } from 'react-redux';
import { useNavigate, Link } from 'react-router-dom';
import { loginSuccess } from '../../store/slices/authSlice';
import api from '../../services/api';

export default function SignupPage() {
  const [formData, setFormData] = useState({
    email: '',
    firstName: '',
    lastName: '',
    password: '',
    confirmPassword: '',
    organizationName: '',
    licenseGrade: 'Super Grade',
  });
  const [error, setError] = useState('');
  const [loading, setLoading] = useState(false);
  const dispatch = useDispatch();
  const navigate = useNavigate();

  const handleChange = (e) => {
    const { name, value } = e.target;
    setFormData((prev) => ({ ...prev, [name]: value }));
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError('');

    // Validation
    if (formData.password !== formData.confirmPassword) {
      setError('Passwords do not match');
      return;
    }

    if (formData.password.length < 8) {
      setError('Password must be at least 8 characters');
      return;
    }

    setLoading(true);

    try {
      const response = await api.post('/auth/register', {
        email: formData.email,
        first_name: formData.firstName,
        last_name: formData.lastName,
        password: formData.password,
        organization_name: formData.organizationName,
        license_grade: formData.licenseGrade,
      });

      const { user, tokens } = response.data;
      dispatch(loginSuccess({ user, tokens }));
      localStorage.setItem('accessToken', tokens.access_token);
      localStorage.setItem('refreshToken', tokens.refresh_token);

      navigate('/dashboard');
    } catch (err) {
      const errorMsg = err.response?.data?.detail || 'Registration failed';
      setError(errorMsg);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="min-h-screen flex items-center justify-center bg-gradient-to-br from-blue-600 to-blue-800">
      <div className="card w-full max-w-md">
        <h1 className="text-2xl font-bold mb-6 text-center">Create GovBid Account</h1>

        {error && (
          <div className="mb-4 p-4 bg-red-100 border border-red-400 text-red-700 rounded">
            {error}
          </div>
        )}

        <form onSubmit={handleSubmit} className="space-y-4">
          <div className="grid grid-cols-2 gap-4">
            <div>
              <label className="block text-sm font-medium mb-1">First Name</label>
              <input
                type="text"
                name="firstName"
                value={formData.firstName}
                onChange={handleChange}
                className="input-field"
                required
              />
            </div>
            <div>
              <label className="block text-sm font-medium mb-1">Last Name</label>
              <input
                type="text"
                name="lastName"
                value={formData.lastName}
                onChange={handleChange}
                className="input-field"
                required
              />
            </div>
          </div>

          <div>
            <label className="block text-sm font-medium mb-1">Email</label>
            <input
              type="email"
              name="email"
              value={formData.email}
              onChange={handleChange}
              className="input-field"
              required
            />
          </div>

          <div>
            <label className="block text-sm font-medium mb-1">Organization Name</label>
            <input
              type="text"
              name="organizationName"
              value={formData.organizationName}
              onChange={handleChange}
              className="input-field"
              required
            />
          </div>

          <div>
            <label className="block text-sm font-medium mb-1">License Grade</label>
            <select
              name="licenseGrade"
              value={formData.licenseGrade}
              onChange={handleChange}
              className="input-field"
            >
              <option>Super Grade</option>
              <option>1st Grade</option>
              <option>2nd Grade</option>
            </select>
          </div>

          <div>
            <label className="block text-sm font-medium mb-1">Password</label>
            <input
              type="password"
              name="password"
              value={formData.password}
              onChange={handleChange}
              placeholder="Min 8 characters"
              className="input-field"
              required
            />
          </div>

          <div>
            <label className="block text-sm font-medium mb-1">Confirm Password</label>
            <input
              type="password"
              name="confirmPassword"
              value={formData.confirmPassword}
              onChange={handleChange}
              className="input-field"
              required
            />
          </div>

          <button
            type="submit"
            disabled={loading}
            className="btn-primary w-full"
          >
            {loading ? 'Creating Account...' : 'Sign Up'}
          </button>
        </form>

        <div className="mt-4 text-center text-sm">
          Already have an account?{' '}
          <Link to="/login" className="text-blue-600 hover:underline font-medium">
            Login
          </Link>
        </div>
      </div>
    </div>
  );
}
```

### Create App Router

**File: `src/frontend/src/App.jsx`**
```javascript
import { BrowserRouter as Router, Routes, Route, Navigate } from 'react-router-dom';
import { useSelector } from 'react-redux';
import LoginPage from './pages/auth/LoginPage';
import SignupPage from './pages/auth/SignupPage';

// ProtectedRoute component
function ProtectedRoute({ children }) {
  const user = useSelector((state) => state.auth.user);
  return user ? children : <Navigate to="/login" />;
}

export default function App() {
  return (
    <Router>
      <Routes>
        {/* Public routes */}
        <Route path="/login" element={<LoginPage />} />
        <Route path="/signup" element={<SignupPage />} />

        {/* Protected routes */}
        <Route
          path="/dashboard"
          element={
            <ProtectedRoute>
              <div>Dashboard Coming Soon</div>
            </ProtectedRoute>
          }
        />

        {/* Default redirect */}
        <Route path="/" element={<Navigate to="/dashboard" />} />
      </Routes>
    </Router>
  );
}
```

### Update Main.jsx

**File: `src/frontend/src/main.jsx`**
```javascript
import React from 'react'
import ReactDOM from 'react-dom/client'
import { Provider } from 'react-redux'
import store from './store/store'
import App from './App.jsx'
import './styles/globals.css'

ReactDOM.createRoot(document.getElementById('root')).render(
  <React.StrictMode>
    <Provider store={store}>
      <App />
    </Provider>
  </React.StrictMode>,
)
```

### Test Login/Signup

```bash
npm run dev
# Navigate to http://localhost:3000
# You should see login page
# Click "Sign up" link to test sign up page
```

### ✅ Success Criteria
- [ ] Login page displays correctly
- [ ] Sign up page displays correctly  
- [ ] Form validation working
- [ ] Can type in all fields
- [ ] Submit buttons functional
- [ ] API calls are being made (check browser console)
- [ ] Responsive on mobile

---

## 📊 PROGRESS AFTER THESE 3 ACTIONS

```
Backend:     ✅ 100% Complete
Frontend:    ⏳ 5% (Login/Signup pages built)
AI/ML:       ⏳ 0%
Testing:     ⏳ 0%
Deployment:  ⏳ 0%
```

---

## 🎯 NEXT 3 ACTIONS (After These Complete)

1. **Build Dashboard Page** (with navigation sidebar)
2. **Build Tender List & Search** (with filters)
3. **Build Bid Creation Form** (with line items)

---

## 🚀 START NOW!

Ready? Run the first command:

```bash
cd "c:\AI AGENT FOR EPC CONTRACT"
npm create vite@latest src/frontend -- --template react
```

Let me know when you've completed these 3 actions, and we'll move to the next phase! 💪
