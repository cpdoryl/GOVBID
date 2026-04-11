import React, { useEffect } from 'react';
import { useNavigate, Link } from 'react-router-dom';
import useAuth from '../../hooks/useAuth';
import useForm from '../../hooks/useForm';
import useNotification from '../../hooks/useNotification';

function SignupPage() {
  const navigate = useNavigate();
  const { register, loading, clearError } = useAuth();
  const { showError, showSuccess } = useNotification();

  // Validation function
  const validateForm = (values) => {
    const newErrors = {};

    if (!values.name) {
      newErrors.name = 'Full name is required';
    } else if (values.name.length < 2) {
      newErrors.name = 'Name must be at least 2 characters';
    }

    if (!values.email) {
      newErrors.email = 'Email is required';
    } else if (!/^[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}$/i.test(values.email)) {
      newErrors.email = 'Invalid email address';
    }

    if (!values.password) {
      newErrors.password = 'Password is required';
    } else if (values.password.length < 8) {
      newErrors.password = 'Password must be at least 8 characters';
    } else if (!/(?=.*[a-z])(?=.*[A-Z])(?=.*\d)/.test(values.password)) {
      newErrors.password = 'Password must contain uppercase, lowercase, and numbers';
    }

    if (!values.confirmPassword) {
      newErrors.confirmPassword = 'Please confirm your password';
    } else if (values.password !== values.confirmPassword) {
      newErrors.confirmPassword = 'Passwords do not match';
    }

    if (!values.acceptTerms) {
      newErrors.acceptTerms = 'You must accept the terms and conditions';
    }

    return newErrors;
  };

  // Form hook
  const form = useForm(
    {
      name: '',
      email: '',
      password: '',
      confirmPassword: '',
      acceptTerms: false,
    },
    async (values) => {
      try {
        await register(values.name, values.email, values.password);
        showSuccess('Registration successful! Redirecting to login...');
        setTimeout(() => navigate('/login'), 1500);
      } catch (err) {
        const errorMessage = err.message || 'Registration failed';
        showError(errorMessage);
      }
    },
    validateForm
  );

  useEffect(() => {
    return () => clearError();
  }, [clearError]);

  return (
    <div className="w-full">
      <h2 className="text-2xl font-bold text-gray-900 mb-6">Create Account</h2>

      <form onSubmit={form.handleSubmit} className="space-y-4">
        {/* Name Field */}
        <div>
          <label htmlFor="name" className="block text-sm font-medium text-gray-700 mb-1">
            Full Name
          </label>
          <input
            id="name"
            type="text"
            name="name"
            value={form.values.name}
            onChange={form.handleChange}
            onBlur={form.handleBlur}
            placeholder="John Doe"
            className={`w-full ${
              form.touched.name && form.errors.name
                ? 'border-red-500 focus:border-red-500 focus:ring-red-200'
                : ''
            }`}
          />
          {form.touched.name && form.errors.name && (
            <p className="mt-1 text-sm text-red-600">{form.errors.name}</p>
          )}
        </div>

        {/* Email Field */}
        <div>
          <label htmlFor="email" className="block text-sm font-medium text-gray-700 mb-1">
            Email Address
          </label>
          <input
            id="email"
            type="email"
            name="email"
            value={form.values.email}
            onChange={form.handleChange}
            onBlur={form.handleBlur}
            placeholder="you@example.com"
            className={`w-full ${
              form.touched.email && form.errors.email
                ? 'border-red-500 focus:border-red-500 focus:ring-red-200'
                : ''
            }`}
          />
          {form.touched.email && form.errors.email && (
            <p className="mt-1 text-sm text-red-600">{form.errors.email}</p>
          )}
        </div>

        {/* Password Field */}
        <div>
          <label htmlFor="password" className="block text-sm font-medium text-gray-700 mb-1">
            Password
          </label>
          <input
            id="password"
            type="password"
            name="password"
            value={form.values.password}
            onChange={form.handleChange}
            onBlur={form.handleBlur}
            placeholder="••••••••"
            className={`w-full ${
              form.touched.password && form.errors.password
                ? 'border-red-500 focus:border-red-500 focus:ring-red-200'
                : ''
            }`}
          />
          {form.touched.password && form.errors.password && (
            <p className="mt-1 text-sm text-red-600">{form.errors.password}</p>
          )}
          <p className="text-xs text-gray-500 mt-1">
            Minimum 8 characters with uppercase, lowercase, and numbers
          </p>
        </div>

        {/* Confirm Password Field */}
        <div>
          <label htmlFor="confirmPassword" className="block text-sm font-medium text-gray-700 mb-1">
            Confirm Password
          </label>
          <input
            id="confirmPassword"
            type="password"
            name="confirmPassword"
            value={form.values.confirmPassword}
            onChange={form.handleChange}
            onBlur={form.handleBlur}
            placeholder="••••••••"
            className={`w-full ${
              form.touched.confirmPassword && form.errors.confirmPassword
                ? 'border-red-500 focus:border-red-500 focus:ring-red-200'
                : ''
            }`}
          />
          {form.touched.confirmPassword && form.errors.confirmPassword && (
            <p className="mt-1 text-sm text-red-600">{form.errors.confirmPassword}</p>
          )}
        </div>

        {/* Terms Checkbox */}
        <div className="flex items-start gap-2">
          <input
            id="acceptTerms"
            type="checkbox"
            name="acceptTerms"
            checked={form.values.acceptTerms}
            onChange={form.handleChange}
            onBlur={form.handleBlur}
            className="mt-1 rounded"
          />
          <label htmlFor="acceptTerms" className="text-sm text-gray-600">
            I agree to the{' '}
            <a href="#" className="text-primary-600 hover:text-primary-700">
              Terms of Service
            </a>{' '}
            and{' '}
            <a href="#" className="text-primary-600 hover:text-primary-700">
              Privacy Policy
            </a>
          </label>
        </div>
        {form.touched.acceptTerms && form.errors.acceptTerms && (
          <p className="text-sm text-red-600">{form.errors.acceptTerms}</p>
        )}

        {/* Submit Button */}
        <button
          type="submit"
          disabled={form.isSubmitting || loading}
          className="btn btn-primary w-full"
        >
          {form.isSubmitting || loading ? (
            <span className="flex items-center justify-center gap-2">
              <div className="spinner"></div>
              Creating account...
            </span>
          ) : (
            'Create Account'
          )}
        </button>
      </form>

      {/* Login Link */}
      <div className="mt-6 text-center">
        <p className="text-gray-600">
          Already have an account?{' '}
          <Link to="/login" className="text-primary-600 hover:text-primary-700 font-medium">
            Sign In
          </Link>
        </p>
      </div>
    </div>
  );
}

export default SignupPage;
