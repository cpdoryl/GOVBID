import React, { useEffect } from 'react';
import { BrowserRouter, Routes, Route, Navigate } from 'react-router-dom';
import { useSelector, useDispatch } from 'react-redux';

// Layouts
import MainLayout from './components/Layout/MainLayout';
import AuthLayout from './components/Layout/AuthLayout';

// Common Components
import ProtectedRoute from './components/Common/ProtectedRoute';
import NotificationCenter from './components/Common/NotificationCenter';

// Pages - Auth
import LoginPage from './pages/auth/LoginPage';
import SignupPage from './pages/auth/SignupPage';
import PasswordResetPage from './pages/auth/PasswordResetPage';

// Pages - Main
import DashboardPage from './pages/dashboard/DashboardPage';
import TenderBrowsePage from './pages/tenders/TenderBrowsePage';
import TenderDetailPage from './pages/tenders/TenderDetailPage';
import BidCreatePage from './pages/bids/BidCreatePage';
import BidListPage from './pages/bids/BidListPage';
import BidDetailPage from './pages/bids/BidDetailPage';
import OrganizationProfilePage from './pages/organization/OrganizationProfilePage';
import VendorProfilePage from './pages/organization/VendorProfilePage';
import TeamManagementPage from './pages/organization/TeamManagementPage';
import AnalyticsPage from './pages/analytics/AnalyticsPage';
import SettingsPage from './pages/settings/SettingsPage';

// Public Route Component (redirect to dashboard if already logged in)
const PublicRoute = ({ children }) => {
  const { isAuthenticated } = useSelector((state) => state.auth);

  if (isAuthenticated) {
    return <Navigate to="/dashboard" replace />;
  }

  return children;
};

function App() {
  const dispatch = useDispatch();

  // Initialize auth from localStorage on app load
  useEffect(() => {
    const user = localStorage.getItem('user');
    const accessToken = localStorage.getItem('accessToken');
    const refreshToken = localStorage.getItem('refreshToken');

    if (user && accessToken) {
      dispatch({
        type: 'auth/loginSuccess',
        payload: {
          user: JSON.parse(user),
          tokens: {
            access_token: accessToken,
            refresh_token: refreshToken,
          },
        },
      });
    }
  }, [dispatch]);

  return (
    <BrowserRouter>
      <NotificationCenter />
      <Routes>
        {/* Public Routes */}
        <Route element={<AuthLayout />}>
          <Route
            path="/login"
            element={
              <PublicRoute>
                <LoginPage />
              </PublicRoute>
            }
          />
          <Route
            path="/signup"
            element={
              <PublicRoute>
                <SignupPage />
              </PublicRoute>
            }
          />
          <Route
            path="/forgot-password"
            element={
              <PublicRoute>
                <PasswordResetPage />
              </PublicRoute>
            }
          />
        </Route>

        {/* Protected Routes */}
        <Route
          element={
            <ProtectedRoute>
              <MainLayout />
            </ProtectedRoute>
          }
>
          <Route path="/dashboard" element={<DashboardPage />} />

          {/* Tender Routes */}
          <Route path="/tenders" element={<TenderBrowsePage />} />
          <Route path="/tenders/:id" element={<TenderDetailPage />} />

          {/* Bid Routes */}
          <Route path="/bids" element={<BidListPage />} />
          <Route path="/bids/create" element={<BidCreatePage />} />
          <Route path="/bids/:id" element={<BidDetailPage />} />

          {/* Organization Routes */}
          <Route path="/organization/profile" element={<OrganizationProfilePage />} />
          <Route path="/organization/vendor" element={<VendorProfilePage />} />
          <Route path="/organization/team" element={<TeamManagementPage />} />

          {/* Analytics Routes */}
          <Route path="/analytics" element={<AnalyticsPage />} />

          {/* Settings Routes */}
          <Route path="/settings" element={<SettingsPage />} />
        </Route>

        {/* Catch all - redirect to dashboard */}
        <Route path="/" element={<Navigate to="/dashboard" replace />} />
        <Route path="*" element={<Navigate to="/dashboard" replace />} />
      </Routes>
    </BrowserRouter>
  );
}

export default App;
