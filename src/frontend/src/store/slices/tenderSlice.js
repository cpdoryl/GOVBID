import { createSlice } from '@reduxjs/toolkit';

const initialState = {
  tenders: [],
  selectedTender: null,
  loading: false,
  error: null,
  filters: {
    portal: null,
    category: null,
    voltageLevel: null,
    status: 'open',
    minValue: null,
    maxValue: null,
  },
  pagination: {
    page: 1,
    limit: 20,
    total: 0,
    totalPages: 0,
  },
  sortBy: 'created_at',
  sortOrder: 'desc',
};

const tenderSlice = createSlice({
  name: 'tender',
  initialState,
  reducers: {
    fetchTendersStart: (state) => {
      state.loading = true;
      state.error = null;
    },
    fetchTendersSuccess: (state, action) => {
      state.loading = false;
      state.tenders = action.payload.tenders;
      state.pagination = {
        page: action.payload.page,
        limit: action.payload.limit,
        total: action.payload.total_count,
        totalPages: action.payload.total_pages,
      };
    },
    fetchTendersFailure: (state, action) => {
      state.loading = false;
      state.error = action.payload;
    },
    setSelectedTender: (state, action) => {
      state.selectedTender = action.payload;
    },
    setFilters: (state, action) => {
      state.filters = { ...state.filters, ...action.payload };
      state.pagination.page = 1; // Reset to first page on filter change
    },
    clearFilters: (state) => {
      state.filters = initialState.filters;
      state.pagination.page = 1;
    },
    setSortBy: (state, action) => {
      state.sortBy = action.payload.sortBy;
      state.sortOrder = action.payload.sortOrder;
      state.pagination.page = 1;
    },
    setPage: (state, action) => {
      state.pagination.page = action.payload;
    },
  },
});

export const {
  fetchTendersStart,
  fetchTendersSuccess,
  fetchTendersFailure,
  setSelectedTender,
  setFilters,
  clearFilters,
  setSortBy,
  setPage,
} = tenderSlice.actions;

export default tenderSlice.reducer;
