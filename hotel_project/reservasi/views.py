import json
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from datetime import datetime
from django.shortcuts import render

@csrf_exempt
def api_reservation(request):
    if request.method == 'POST':
        try:
            # 1. Ambil data dari body JSON
            data = json.loads(request.body)
            checkin_str = data.get('checkin_date')
            checkout_str = data.get('checkout_date')

            # Validasi input kosong
            if not checkin_str or not checkout_str:
                return JsonResponse({'message': 'Tanggal harus diisi'}, status=400)

            # 2. Konversi String ke Tanggal (Logika Bahasa Python)
            checkin_date = datetime.strptime(checkin_str, '%Y-%m-%d').date()
            checkout_date = datetime.strptime(checkout_str, '%Y-%m-%d').date()
            today = datetime.now().date()

            errors = {}

            # --- VALIDASI LOGIKA ---
            
            # Cek 1: Checkin tidak boleh masa lalu
            if checkin_date < today:
                errors['checkin_date'] = "Tanggal check-in tidak boleh di masa lalu."

            # Cek 2: Checkout harus minimal 1 hari SETELAH checkin
            if checkout_date <= checkin_date:
                errors['checkout_date'] = "Tanggal check-out harus minimal 1 hari setelah check-in."

            # Cek 3: Checkout tidak boleh masa lalu
            if checkout_date < today:
                errors['checkout_date'] = "Tanggal check-out tidak boleh di masa lalu."

            # 3. Respon Error (Status 400)
            if errors:
                return JsonResponse({
                    'status': 'error',
                    'errors': errors
                }, status=400)

            # 4. Respon Sukses (Status 200)
            return JsonResponse({
                'status': 'success',
                'message': 'Reservasi berhasil divalidasi!'
            }, status=200)

        except ValueError:
            return JsonResponse({'message': 'Format tanggal salah'}, status=400)

    return JsonResponse({'message': 'Method not allowed'}, status=405)

def home(request):
    return render(request, 'index.html')