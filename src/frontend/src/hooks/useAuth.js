import { useSelector, useDispatch } from 'react-redux';
import { useCallback } from 'react';
import { loginStart, loginSuccess, loginFailure, logout, setError } from '../store/slices/authSlice';
import authService from '../services/auth';

/**
 * useAuth Hook
 * Provides authentication methods and state
 */
export const useAuth = () => {
  const dispatch = useDispatch();
  const auth = useSelector((state) => state.auth);

  /**
   * Login user
   */
  const login = useCallback(
    async (email, password) => {
      dispatch(loginStart());
      try {
        const response = await authService.login(email, password);
        dispatch(
          loginSuccess({
            user: response.user,
            tokens: {
              access_token: response.access_token,
              refresh_token: response.refresh_token,
            },
          })
        );
        return response;
      } catch (error) {
        const errorMessage = error.message || 'Login failed';
        dispatch(loginFailure(errorMessage));
        throw error;
      }
    },
    [dispatch]
  );

  /**
   * Register user
   */
  const register = useCallback(
    async (name, email, password) => {
      dispatch(loginStart());
      try {
        const response = await authService.register({
          name,
          email,
          password,
        });
        return response;
      } catch (error) {
        const errorMessage = error.message || 'Registration failed';
        dispatch(loginFailure(errorMessage));
        throw error;
      }
    },
    [dispatch]
  );

  /**
   * Logout user
   */
  const logoutUser = useCallback(async () => {
    try {
      await authService.logout();
      dispatch(logout());
    } catch (error) {
      console.error('Logout error:', error);
      // Still dispatch logout even if API call fails
      dispatch(logout());
    }
  }, [dispatch]);

  /**
   * Request password reset
   */
  const forgotPassword = useCallback(
    async (email) => {
      dispatch(loginStart());
      try {
        const response = await authService.forgotPassword(email);
        dispatch(loginSuccess({}));
        return response;
      } catch (error) {
        const errorMessage = error.message || 'Failed to send reset link';
        dispatch(loginFailure(errorMessage));
        throw error;
      }
    },
    [dispatch]
  );

  /**
   * Reset password
   */
  const resetPassword = useCallback(
    async (token, password) => {
      dispatch(loginStart());
      try {
        const response = await authService.resetPassword(token, password);
        dispatch(loginSuccess({}));
        return response;
      } catch (error) {
        const errorMessage = error.message || 'Failed to reset password';
        dispatch(loginFailure(errorMessage));
        throw error;
      }
    },
    [dispatch]
  );

  /**
   * Verify email
   */
  const verifyEmail = useCallback(
    async (token) => {
      dispatch(loginStart());
      try {
        const response = await authService.verifyEmail(token);
        dispatch(loginSuccess({}));
        return response;
      } catch (error) {
        const errorMessage = error.message || 'Email verification failed';
        dispatch(loginFailure(errorMessage));
        throw error;
      }
    },
    [dispatch]
  );

  /**
   * Clear error
   */
  const clearError = useCallback(() => {
    dispatch(setError(null));
  }, [dispatch]);

  /**
   * Get user
   */
  const user = auth.user || null;
  const isAuthenticated = auth.isAuthenticated;
  const loading = auth.loading;
  const error = auth.error;

  return {
    user,
    isAuthenticated,
    loading,
    error,
    login,
    register,
    logout: logoutUser,
    forgotPassword,
    resetPassword,
    verifyEmail,
    clearError,
  };
};

export default useAuth;
