import { configureStore } from '@reduxjs/toolkit';
import authReducer from './slices/authSlice';
import tenderReducer from './slices/tenderSlice';
import bidReducer from './slices/bidSlice';
import uiReducer from './slices/uiSlice';

export const store = configureStore({
  reducer: {
    auth: authReducer,
    tender: tenderReducer,
    bid: bidReducer,
    ui: uiReducer,
  },
  middleware: (getDefaultMiddleware) =>
    getDefaultMiddleware({
      serializableCheck: {
        ignoredActions: ['auth/loginSuccess'],
      },
    }),
});

export default store;
