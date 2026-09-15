import { Component, inject, OnInit } from '@angular/core';
import { ApiService } from '../../services/api.service';
import { JsonPipe } from '@angular/common';

@Component({
  selector: 'app-upload',
  standalone: true,
  imports: [JsonPipe],
  templateUrl: './upload.html',
  styleUrl: './upload.css'
})
export class Upload implements OnInit {

apiService: ApiService = inject(ApiService);
  selectedFile!: File;

  response: any;

  ngOnInit(): void {

  }

  onFileSelected(event: any) {

    this.selectedFile = event.target.files[0];

  }

  uploadFile() {

    if (!this.selectedFile)
      return;

    this.apiService.uploadDataset(this.selectedFile)
      .subscribe({

        next: (data:any) => {

          this.response = data;

          console.log(data);

        },

        error: (err:any) => {

          console.log(err);

        }

      });

  }

}