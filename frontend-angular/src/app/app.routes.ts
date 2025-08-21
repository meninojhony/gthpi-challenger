import { Routes } from '@angular/router';
import { Pessoas } from './pessoas/pessoas';

export const routes: Routes = [
  { path: '', component: Pessoas },
  { path: 'pessoas', component: Pessoas },
  { path: '**', redirectTo: '' }
];
