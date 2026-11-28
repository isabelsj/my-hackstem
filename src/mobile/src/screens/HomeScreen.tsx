import React, { useState } from 'react';
import {
  ScrollView,
  StyleSheet,
  Text,
  TouchableOpacity,
  View,
} from 'react-native';
import { Header } from '../components/Header';
import { DecisionBanner } from '../components/DecisionBanner';
import { OfflineBanner } from '../components/OfflineBanner';
import { ActionRecommendation, Role, TaskId, WorkingWindow } from '../types';
import { t } from '../i18n';

const TECHNICIAN_TASKS: TaskId[] = [
  'blade_delamination_repair',
  'blade_replacement',
  'tower_nacelle_inspection',
];

const MANAGER_TASKS: TaskId[] = [
  'crane_operation',
  'major_corrective_maintenance',
  'site_access_authorization',
];

export const HomeScreen: React.FC = () => {
  const [role, setRole] = useState<Role>('site_technician');
  const [selectedTask, setSelectedTask] = useState<TaskId>('blade_delamination_repair');
  const [isOnline, setIsOnline] = useState<boolean>(true);
  
  // Assessment state
  const [action, setAction] = useState<ActionRecommendation>('DELAY');
  const [safeWindow, setSafeWindow] = useState<WorkingWindow | null>({
    start_time: '2026-12-03T08:00:00Z',
    end_time: '2026-12-03T12:00:00Z',
    duration_hours: 4,
  });
  const [explanation, setExplanation] = useState<string>(
    'Perform repair between 08:00 and 12:00. Morning wind is acceptable (<8 m/s), but lightning probability rises to 45% after 14:00.'
  );

  const availableTasks = role === 'site_technician' ? TECHNICIAN_TASKS : MANAGER_TASKS;

  const handleAssess = () => {
    if (selectedTask === 'blade_delamination_repair') {
      setAction('DELAY');
      setSafeWindow({
        start_time: '2026-12-03T08:00:00Z',
        end_time: '2026-12-03T12:00:00Z',
        duration_hours: 4,
      });
      setExplanation(
        'Plan the repair between 08:00 and 12:00. Safe weather window identified. High lightning hazard after 14:00.'
      );
    } else if (selectedTask === 'tower_nacelle_inspection') {
      setAction('GO');
      setSafeWindow({
        start_time: '2026-12-03T07:00:00Z',
        end_time: '2026-12-03T11:00:00Z',
        duration_hours: 4,
      });
      setExplanation(
        'Conditions are currently safe to perform tower/nacelle inspection. Wind gusts remain below 12 m/s.'
      );
    } else {
      setAction('NO_GO');
      setSafeWindow(null);
      setExplanation(
        'NO-GO: Unfavorable weather window. Sustained wind gusts and precipitation violate safety thresholds.'
      );
    }
  };

  return (
    <View style={styles.container}>
      <Header
        currentRole={role}
        onRoleChange={(newRole) => {
          setRole(newRole);
          setSelectedTask(newRole === 'site_technician' ? TECHNICIAN_TASKS[0] : MANAGER_TASKS[0]);
        }}
        isOnline={isOnline}
        onToggleOnline={() => setIsOnline(!isOnline)}
      />

      <OfflineBanner visible={!isOnline} />

      <ScrollView contentContainerStyle={styles.content}>
        <Text style={styles.sectionTitle}>Select Operational Task</Text>
        <View style={styles.tasksList}>
          {availableTasks.map((taskId) => {
            const isSelected = taskId === selectedTask;
            return (
              <TouchableOpacity
                key={taskId}
                style={[styles.taskCard, isSelected && styles.selectedTaskCard]}
                onPress={() => setSelectedTask(taskId)}
              >
                <Text style={[styles.taskCardText, isSelected && styles.selectedTaskCardText]}>
                  {t(`tasks.${taskId}`)}
                </Text>
              </TouchableOpacity>
            );
          })}
        </View>

        <TouchableOpacity style={styles.assessButton} onPress={handleAssess}>
          <Text style={styles.assessButtonText}>⚡ {t('assess_button')}</Text>
        </TouchableOpacity>

        <Text style={styles.sectionTitle}>Safety Assessment Result</Text>
        <DecisionBanner action={action} window={safeWindow} explanation={explanation} />
      </ScrollView>
    </View>
  );
};

const styles = StyleSheet.create({
  container: {
    flex: 1,
    backgroundColor: '#f5f7fa',
  },
  content: {
    padding: 16,
  },
  sectionTitle: {
    fontSize: 15,
    fontWeight: '700',
    color: '#263238',
    marginTop: 10,
    marginBottom: 8,
  },
  tasksList: {
    marginBottom: 12,
  },
  taskCard: {
    backgroundColor: '#ffffff',
    padding: 14,
    borderRadius: 8,
    borderWidth: 1,
    borderColor: '#e0e0e0',
    marginBottom: 8,
  },
  selectedTaskCard: {
    borderColor: '#006478',
    backgroundColor: '#e6f3f5',
  },
  taskCardText: {
    fontSize: 14,
    color: '#37474f',
    fontWeight: '500',
  },
  selectedTaskCardText: {
    color: '#006478',
    fontWeight: '700',
  },
  assessButton: {
    backgroundColor: '#006478',
    paddingVertical: 14,
    borderRadius: 8,
    alignItems: 'center',
    marginVertical: 10,
    shadowColor: '#000',
    shadowOpacity: 0.1,
    shadowRadius: 4,
    elevation: 2,
  },
  assessButtonText: {
    color: '#ffffff',
    fontSize: 16,
    fontWeight: 'bold',
  },
});
