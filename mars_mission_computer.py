import random
import time
import json
import os
from datetime import datetime

class DummySensor:
    '''
    [수행과제 4] 환경 데이터를 제공하는 가상 센서 클래스 
    '''
    def __init__(self):
        # [수행과제 3] 환경 변수 초기화 
        self.env_values = {
            'mars_base_internal_temperature': 0,
            'mars_base_external_temperature': 0,
            'mars_base_internal_humidity': 0,
            'mars_base_external_illuminance': 0,
            'mars_base_internal_co2': 0,
            'mars_base_internal_oxygen': 0
        }

    def set_env(self):
        # 환경 데이터 랜덤 생성 
        self.env_values['mars_base_internal_temperature'] = random.uniform(18, 30)
        self.env_values['mars_base_external_temperature'] = random.uniform(0, 21)
        self.env_values['mars_base_internal_humidity'] = random.uniform(50, 60)
        self.env_values['mars_base_external_illuminance'] = random.uniform(500, 715)
        self.env_values['mars_base_internal_co2'] = random.uniform(0.02, 0.1)
        self.env_values['mars_base_internal_oxygen'] = random.uniform(4, 7)

    def get_env(self):
        # [중요] 절대 경로를 사용하여 파일 생성 보장
        current_dir = os.path.dirname(os.path.abspath(__file__))
        file_path = os.path.join(current_dir, 'mission_log.txt')
        
        now = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        log_entry = (
            f"[{now}] "
            f"내부온도: {self.env_values['mars_base_internal_temperature']:.2f}, "
            f"외부온도: {self.env_values['mars_base_external_temperature']:.2f}, "
            f"내부습도: {self.env_values['mars_base_internal_humidity']:.2f}, "
            f"외부광량: {self.env_values['mars_base_external_illuminance']:.2f}, "
            f"CO2농도: {self.env_values['mars_base_internal_co2']:.3f}, "
            f"산소농도: {self.env_values['mars_base_internal_oxygen']:.2f}\n"
        )
        
        # 파일 기록 모드 ('a'는 추가, 없으면 자동 생성) 
        with open(file_path, 'a', encoding='utf-8') as f:
            f.write(log_entry)
            f.flush() # 버퍼를 비워 즉시 저장
            
        return self.env_values

class MissionComputer:
    ''' [수행과제 1] MissionComputer 클래스 정의  '''
    def __init__(self):
        # [수행과제 2, 3] 환경 값 저장 사전 객체 
        self.env_values = {}
        # [수행과제 4] DummySensor 인스턴스화 
        self.ds = DummySensor()
        
        # [보너스 2] 평균 계산용 변수
        self.history = []
        self.start_time = time.time()

    def get_sensor_data(self):
        ''' [수행과제 5, 6] 데이터 수집 및 5초 주기 반복  '''
        try:
            print('--- 화성 미션 컴퓨터 기동 시작 ---')
            while True:
                self.ds.set_env()
                self.env_values = self.ds.get_env()
                
                self.history.append(self.env_values.copy())

                # [수행과제 6] JSON 형태로 화면 출력 
                print(f"\n[실시간 데이터 - {datetime.now().strftime('%H:%M:%S')}]")
                print(json.dumps(self.env_values, indent=4, ensure_ascii=False))

                # [보너스 2] 5분(300초) 주기 평균값 리포트
                if time.time() - self.start_time >= 300:
                    self.display_average()
                    self.start_time = time.time()
                    self.history = []

                # [수행과제 6] 5초에 한번씩 반복 
                time.sleep(5)

        except KeyboardInterrupt:
            # [보너스 1] 특정 키(Ctrl+C) 입력 시 종료 메시지
            print('\nSystem stopped....')

    def display_average(self):
        print('\n' + '='*50)
        print('          [5분간의 환경 데이터 평균 리포트]          ')
        for key in self.env_values.keys():
            avg = sum(d[key] for d in self.history) / len(self.history)
            print(f'- {key}: {avg:.2f}')
        print('='*50 + '\n')

if __name__ == '__main__':
    # [수행과제 7, 8] RunComputer 인스턴스화 및 호출 
    RunComputer = MissionComputer()
    RunComputer.get_sensor_data()