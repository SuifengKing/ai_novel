import axios, { type AxiosInstance, type AxiosError, type InternalAxiosRequestConfig, type AxiosRequestConfig } from 'axios';

// API基础配置
const BASE_URL = import.meta.env.VITE_API_BASE_URL || '';

// API响应类型
export interface ApiResponse<T = unknown> {
  code: number;
  message: string;
  data: T;
}

// 创建Axios实例
const axiosInstance: AxiosInstance = axios.create({
  baseURL: BASE_URL,
  timeout: 600000, // 10分钟，用于AI生成等长时间操作
  headers: {
    'Content-Type': 'application/json',
  },
});

// 请求拦截器
axiosInstance.interceptors.request.use(
  (config: InternalAxiosRequestConfig) => {
    // 可以在这里添加token等认证信息
    // const token = localStorage.getItem('token');
    // if (token) {
    //   config.headers.Authorization = `Bearer ${token}`;
    // }
    return config;
  },
  (error: AxiosError) => {
    return Promise.reject(error);
  }
);

// 响应拦截器
// eslint-disable-next-line @typescript-eslint/no-explicit-any
axiosInstance.interceptors.response.use(
  (response): any => {
    return response.data;
  },
  (error: AxiosError) => {
    // 统一错误处理
    if (error.response) {
      // 服务器返回错误
      const { status, data } = error.response as { status: number; data: unknown };

      switch (status) {
        case 400:
          console.error('请求参数错误:', data);
          break;
        case 401:
          console.error('未授权:', data);
          break;
        case 403:
          console.error('禁止访问:', data);
          break;
        case 404:
          console.error('资源不存在:', data);
          break;
        case 500:
          console.error('服务器错误:', data);
          break;
        default:
          console.error('未知错误:', data);
      }

      return Promise.reject(error);
    } else if (error.request) {
      // 请求已发送但没有收到响应
      console.error('网络错误:', error.message);
      return Promise.reject(error);
    } else {
      // 请求配置错误
      console.error('请求配置错误:', error.message);
      return Promise.reject(error);
    }
  }
);

// 封装API方法，让TypeScript知道返回的是ApiResponse<T>而不是AxiosResponse<T>
const api = {
  get: <T>(url: string, config?: AxiosRequestConfig): Promise<ApiResponse<T>> => {
    return axiosInstance.get(url, config) as unknown as Promise<ApiResponse<T>>;
  },

  post: <T>(url: string, data?: unknown, config?: AxiosRequestConfig): Promise<ApiResponse<T>> => {
    return axiosInstance.post(url, data, config) as unknown as Promise<ApiResponse<T>>;
  },

  put: <T>(url: string, data?: unknown, config?: AxiosRequestConfig): Promise<ApiResponse<T>> => {
    return axiosInstance.put(url, data, config) as unknown as Promise<ApiResponse<T>>;
  },

  patch: <T>(url: string, data?: unknown, config?: AxiosRequestConfig): Promise<ApiResponse<T>> => {
    return axiosInstance.patch(url, data, config) as unknown as Promise<ApiResponse<T>>;
  },

  delete: <T>(url: string, config?: AxiosRequestConfig): Promise<ApiResponse<T>> => {
    return axiosInstance.delete(url, config) as unknown as Promise<ApiResponse<T>>;
  },
};

export default api;