import React from 'react';
import { StyleSheet, Text, TouchableOpacity, View } from 'react-native';
import { Role } from '../types';
import { t } from '../i18n';

interface HeaderProps {
  currentRole: Role;
  onRoleChange: (role: Role) => void;
  isOnline: boolean;
  onToggleOnline: () => void;
}

export const Header: React.FC<HeaderProps> = ({
  currentRole,
  onRoleChange,
  isOnline,
  onToggleOnline,
}) => {
  return (
    <View style={styles.container}>
      <View style={styles.topRow}>
        <View>
          <Text style={styles.title}>{t('app_title')}</Text>
          <Text style={styles.subtitle}>{t('wind_farm')} (51.65°N, 9.83°E)</Text>
        </View>
        <TouchableOpacity
          style={[styles.badge, isOnline ? styles.onlineBadge : styles.offlineBadge]}
          onPress={onToggleOnline}
        >
          <Text style={styles.badgeText}>{isOnline ? 'ONLINE' : 'OFFLINE'}</Text>
        </TouchableOpacity>
      </View>

      <View style={styles.roleContainer}>
        <TouchableOpacity
          style={[styles.roleTab, currentRole === 'site_technician' && styles.activeTab]}
          onPress={() => onRoleChange('site_technician')}
        >
          <Text style={[styles.roleText, currentRole === 'site_technician' && styles.activeRoleText]}>
            {t('role_technician')}
          </Text>
        </TouchableOpacity>
        <TouchableOpacity
          style={[styles.roleTab, currentRole === 'site_manager' && styles.activeTab]}
          onPress={() => onRoleChange('site_manager')}
        >
          <Text style={[styles.roleText, currentRole === 'site_manager' && styles.activeRoleText]}>
            {t('role_manager')}
          </Text>
        </TouchableOpacity>
      </View>
    </View>
  );
};

const styles = StyleSheet.create({
  container: {
    backgroundColor: '#006478',
    paddingTop: 45,
    paddingHorizontal: 16,
    paddingBottom: 16,
  },
  topRow: {
    flexDirection: 'row',
    justifyContent: 'space-between',
    alignItems: 'center',
  },
  title: {
    fontSize: 20,
    fontWeight: 'bold',
    color: '#ffffff',
  },
  subtitle: {
    fontSize: 12,
    color: '#d0e5ea',
    marginTop: 2,
  },
  badge: {
    paddingVertical: 4,
    paddingHorizontal: 8,
    borderRadius: 12,
  },
  onlineBadge: {
    backgroundColor: '#2e7d32',
  },
  offlineBadge: {
    backgroundColor: '#d32f2f',
  },
  badgeText: {
    color: '#ffffff',
    fontSize: 10,
    fontWeight: 'bold',
  },
  roleContainer: {
    flexDirection: 'row',
    marginTop: 14,
    backgroundColor: 'rgba(255, 255, 255, 0.15)',
    borderRadius: 8,
    padding: 3,
  },
  roleTab: {
    flex: 1,
    paddingVertical: 8,
    alignItems: 'center',
    borderRadius: 6,
  },
  activeTab: {
    backgroundColor: '#ffffff',
  },
  roleText: {
    color: '#ffffff',
    fontSize: 13,
    fontWeight: '600',
  },
  activeRoleText: {
    color: '#006478',
  },
});
