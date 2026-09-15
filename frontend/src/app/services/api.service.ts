import { Injectable, inject } from '@angular/core';
import { HttpClient } from '@angular/common/http';

@Injectable({
  providedIn: 'root',

})
export class ApiService {

  private http = inject(HttpClient);

  private baseUrl = 'http://127.0.0.1:8000';

  getHealth() {
    return this.http.get(`${this.baseUrl}/health`);
  }
  
uploadDataset(file: File) {

  const formData = new FormData();

  formData.append('file', file);

  return this.http.post(
    `${this.baseUrl}/upload`,
    formData
  );

}
}