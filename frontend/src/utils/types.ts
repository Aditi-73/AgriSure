export type ApiResponse<T> = {
  status: string;
  data: T;
  message: string;
};

export type CropRecommendation = {
  crop: string;
  confidence: number;
  expected_yield: string;
  ideal_conditions: string;
  tips: string[];
};
