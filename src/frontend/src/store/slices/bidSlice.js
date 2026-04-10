import { createSlice } from '@reduxjs/toolkit';

const initialState = {
  bids: [],
  selectedBid: null,
  loading: false,
  error: null,
  generatingBid: false,
  generationProgress: 0,
  filters: {
    status: 'all', // all, draft, submitted, approved, rejected
    tenderId: null,
    dateRange: null,
  },
  pagination: {
    page: 1,
    limit: 10,
    total: 0,
    totalPages: 0,
  },
  currentBidEdit: {
    tenderData: null,
    boqItems: [],
    methodStatement: '',
    timeline: '',
    completionStatus: {
      boq: false,
      methodStatement: false,
      compliance: false,
      pricing: false,
    },
  },
};

const bidSlice = createSlice({
  name: 'bid',
  initialState,
  reducers: {
    fetchBidsStart: (state) => {
      state.loading = true;
      state.error = null;
    },
    fetchBidsSuccess: (state, action) => {
      state.loading = false;
      state.bids = action.payload.bids;
      state.pagination = {
        page: action.payload.page,
        limit: action.payload.limit,
        total: action.payload.total,
        totalPages: action.payload.totalPages,
      };
    },
    fetchBidsFailure: (state, action) => {
      state.loading = false;
      state.error = action.payload;
    },
    generateBidStart: (state, action) => {
      state.generatingBid = true;
      state.generationProgress = 0;
      state.currentBidEdit.tenderData = action.payload;
    },
    generateBidProgress: (state, action) => {
      state.generationProgress = action.payload;
    },
    generateBidSuccess: (state, action) => {
      state.generatingBid = false;
      state.generationProgress = 100;
      state.currentBidEdit.boqItems = action.payload.boqItems || [];
      state.currentBidEdit.methodStatement = action.payload.methodStatement || '';
      state.currentBidEdit.completionStatus.boq = true;
      state.currentBidEdit.completionStatus.methodStatement = true;
    },
    generateBidFailure: (state, action) => {
      state.generatingBid = false;
      state.error = action.payload;
    },
    setSelectedBid: (state, action) => {
      state.selectedBid = action.payload;
    },
    updateBidEdit: (state, action) => {
      state.currentBidEdit = { ...state.currentBidEdit, ...action.payload };
    },
    updateCompletionStatus: (state, action) => {
      state.currentBidEdit.completionStatus = {
        ...state.currentBidEdit.completionStatus,
        ...action.payload,
      };
    },
    clearBidEdit: (state) => {
      state.currentBidEdit = initialState.currentBidEdit;
      state.generatingBid = false;
      state.generationProgress = 0;
    },
    setBidFilters: (state, action) => {
      state.filters = { ...state.filters, ...action.payload };
      state.pagination.page = 1;
    },
    setBidPage: (state, action) => {
      state.pagination.page = action.payload;
    },
    clearBidError: (state) => {
      state.error = null;
    },
  },
});

export const {
  fetchBidsStart,
  fetchBidsSuccess,
  fetchBidsFailure,
  generateBidStart,
  generateBidProgress,
  generateBidSuccess,
  generateBidFailure,
  setSelectedBid,
  updateBidEdit,
  updateCompletionStatus,
  clearBidEdit,
  setBidFilters,
  setBidPage,
  clearBidError,
} = bidSlice.actions;

export default bidSlice.reducer;
