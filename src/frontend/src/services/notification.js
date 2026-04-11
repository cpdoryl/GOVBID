import store from '../store/store';
import { addNotification, removeNotification } from '../store/slices/uiSlice';

/**
 * Notification Service
 * Manages toast/notification display through Redux
 */

export const notificationService = {
  /**
   * Show success notification
   */
  success: (message, duration = 5000) => {
    const notificationId = Date.now();
    store.dispatch(
      addNotification({
        type: 'success',
        message,
        duration,
      })
    );

    if (duration > 0) {
      setTimeout(() => {
        store.dispatch(removeNotification(notificationId));
      }, duration);
    }

    return notificationId;
  },

  /**
   * Show error notification
   */
  error: (message, duration = 7000) => {
    const notificationId = Date.now();
    store.dispatch(
      addNotification({
        type: 'error',
        message,
        duration,
      })
    );

    if (duration > 0) {
      setTimeout(() => {
        store.dispatch(removeNotification(notificationId));
      }, duration);
    }

    return notificationId;
  },

  /**
   * Show warning notification
   */
  warning: (message, duration = 6000) => {
    const notificationId = Date.now();
    store.dispatch(
      addNotification({
        type: 'warning',
        message,
        duration,
      })
    );

    if (duration > 0) {
      setTimeout(() => {
        store.dispatch(removeNotification(notificationId));
      }, duration);
    }

    return notificationId;
  },

  /**
   * Show info notification
   */
  info: (message, duration = 5000) => {
    const notificationId = Date.now();
    store.dispatch(
      addNotification({
        type: 'info',
        message,
        duration,
      })
    );

    if (duration > 0) {
      setTimeout(() => {
        store.dispatch(removeNotification(notificationId));
      }, duration);
    }

    return notificationId;
  },

  /**
   * Remove notification by ID
   */
  remove: (notificationId) => {
    store.dispatch(removeNotification(notificationId));
  },

  /**
   * Clear all notifications
   */
  clearAll: () => {
    // This would need a new action in uiSlice
    store.dispatch(clearNotifications());
  },
};

export default notificationService;
