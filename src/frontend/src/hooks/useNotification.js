import { useCallback } from 'react';
import { useDispatch } from 'react-redux';
import { addNotification, removeNotification, clearNotifications } from '../store/slices/uiSlice';

/**
 * useNotification Hook
 * Provides notification/toast methods
 */
export const useNotification = () => {
  const dispatch = useDispatch();

  /**
   * Show success notification
   */
  const showSuccess = useCallback(
    (message, duration = 5000) => {
      const notificationId = Date.now();
      dispatch(
        addNotification({
          type: 'success',
          message,
          duration,
        })
      );

      if (duration > 0) {
        setTimeout(() => {
          dispatch(removeNotification(notificationId));
        }, duration);
      }

      return notificationId;
    },
    [dispatch]
  );

  /**
   * Show error notification
   */
  const showError = useCallback(
    (message, duration = 7000) => {
      const notificationId = Date.now();
      dispatch(
        addNotification({
          type: 'error',
          message,
          duration,
        })
      );

      if (duration > 0) {
        setTimeout(() => {
          dispatch(removeNotification(notificationId));
        }, duration);
      }

      return notificationId;
    },
    [dispatch]
  );

  /**
   * Show warning notification
   */
  const showWarning = useCallback(
    (message, duration = 6000) => {
      const notificationId = Date.now();
      dispatch(
        addNotification({
          type: 'warning',
          message,
          duration,
        })
      );

      if (duration > 0) {
        setTimeout(() => {
          dispatch(removeNotification(notificationId));
        }, duration);
      }

      return notificationId;
    },
    [dispatch]
  );

  /**
   * Show info notification
   */
  const showInfo = useCallback(
    (message, duration = 5000) => {
      const notificationId = Date.now();
      dispatch(
        addNotification({
          type: 'info',
          message,
          duration,
        })
      );

      if (duration > 0) {
        setTimeout(() => {
          dispatch(removeNotification(notificationId));
        }, duration);
      }

      return notificationId;
    },
    [dispatch]
  );

  /**
   * Remove notification
   */
  const removeNotif = useCallback(
    (notificationId) => {
      dispatch(removeNotification(notificationId));
    },
    [dispatch]
  );

  /**
   * Clear all notifications
   */
  const clearAll = useCallback(() => {
    dispatch(clearNotifications());
  }, [dispatch]);

  return {
    showSuccess,
    showError,
    showWarning,
    showInfo,
    removeNotification: removeNotif,
    clearNotifications: clearAll,
  };
};

export default useNotification;
